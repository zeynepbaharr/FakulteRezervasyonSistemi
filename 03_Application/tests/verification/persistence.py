"""NFR-05: a real server restart with one temporary, persistent SQLite file."""
import os
import re
import secrets
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import requests

root = Path(__file__).resolve().parents[3]
manage = [sys.executable, str(root / "03_Application/src/manage.py")]


def start_server(env, log):
    server = subprocess.Popen(manage + ["runserver", "127.0.0.1:8012", "--noreload"], env=env, stdout=log, stderr=subprocess.STDOUT)
    for _ in range(50):
        try:
            if requests.get("http://127.0.0.1:8012/giris/", timeout=2).status_code == 200:
                return server
        except requests.RequestException:
            time.sleep(.2)
    server.terminate()
    server.wait(timeout=15)
    raise RuntimeError("Persistence test server did not start")


with tempfile.TemporaryDirectory(prefix="faculty-persistence-") as temp:
    env = {k: v for k, v in os.environ.items() if not k.startswith("POSTGRES_")}
    env.update(DJANGO_DEBUG="1", SQLITE_PATH=str(Path(temp) / "persistence.sqlite3"), SYNTHETIC_PASSWORD=secrets.token_urlsafe(16))
    subprocess.run(manage + ["migrate", "--noinput"], env=env, check=True, stdout=subprocess.DEVNULL)
    seed = """
import os
from datetime import timedelta
from django.utils import timezone
from apps.accounts.models import User
from apps.rooms.models import Faculty, Room
from apps.rooms.services import reserve
student = User.objects.create_user('persist-student', email='persist-student@example.test', password=os.environ['SYNTHETIC_PASSWORD'])
faculty = Faculty.objects.create(name='Sentetik Kalıcılık Fakültesi')
room = Room.objects.create(faculty=faculty, name='Sentetik Kalıcılık Odası', capacity=6)
item = reserve(student.pk, room.pk, timezone.localdate() + timedelta(days=1), 10, 2, 'individual', None)
print(item.pk)
"""
    result = subprocess.run(manage + ["shell", "-c", seed], env=env, check=True, capture_output=True, text=True)
    number = int(result.stdout.strip().splitlines()[-1])
    with (Path(temp) / "server.log").open("w") as log:
        server = start_server(env, log)
        session = requests.Session()
        try:
            response = session.get("http://127.0.0.1:8012/giris/", timeout=5)
            token = re.search('name="csrfmiddlewaretoken" value="([^"]+)"', response.text)[1]
            session.post("http://127.0.0.1:8012/giris/", {"email": "persist-student@example.test", "password": env["SYNTHETIC_PASSWORD"], "csrfmiddlewaretoken": token}, timeout=10).raise_for_status()
            before = session.get("http://127.0.0.1:8012/rezervasyonlarim/", timeout=5)
            assert before.status_code == 200 and f"Rezervasyon no: {number}" in before.text
        finally:
            server.terminate()
            server.wait(timeout=15)
        server = start_server(env, log)
        try:
            after = session.get("http://127.0.0.1:8012/rezervasyonlarim/", timeout=5)
            assert after.status_code == 200 and f"Rezervasyon no: {number}" in after.text
            assert "Sentetik Kalıcılık Odası" in after.text and "Aktif" in after.text
        finally:
            server.terminate()
            server.wait(timeout=15)
    print(f"NFR-05 PASS: two real server processes; HTTP {before.status_code}/{after.status_code}; reservation id={number}; room, status and session survived restart.")
