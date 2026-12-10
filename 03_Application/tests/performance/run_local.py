"""Run a five minute load measurement against an explicitly isolated database."""
import os
import secrets
import subprocess
import sys
import time
from pathlib import Path
from urllib.request import urlopen

root = Path(__file__).resolve().parents[3]
output = Path(os.environ.get("PERFORMANCE_EVIDENCE_DIR", str(root / "05_Dynamic_Testing/Evidence/Improvement/Performance")))
if output.exists() and any(output.iterdir()):
    raise SystemExit("Evidence directory is not empty; choose a new PERFORMANCE_EVIDENCE_DIR to preserve earlier measurements.")
output.mkdir(parents=True, exist_ok=True)
env = dict(os.environ, DJANGO_DEBUG="1", LOAD_PASSWORD=secrets.token_urlsafe(24),
           LOAD_RESULT_PATH=str(output / "summary.json"))
if not env.get("POSTGRES_DB", "").startswith("faculty_perf_"):
    raise SystemExit("POSTGRES_DB must name a separate faculty_perf_ database.")
manage = [sys.executable, str(root / "03_Application/src/manage.py")]
subprocess.run(manage + ["migrate", "--noinput"], env=env, check=True, stdout=subprocess.DEVNULL)
with (root / "03_Application/tests/performance/seed.py").open() as seed, (output / "data.txt").open("w") as log:
    subprocess.run(manage + ["shell"], stdin=seed, stdout=log, env=env, check=True)
with (output / "server.log").open("w") as server_log:
    server = subprocess.Popen(manage + ["runserver", "127.0.0.1:8011", "--noreload"], env=env, stdout=server_log, stderr=subprocess.STDOUT)
    try:
        for _ in range(50):
            try:
                with urlopen("http://127.0.0.1:8011/giris/", timeout=2) as response:
                    if response.status == 200:
                        break
            except OSError:
                time.sleep(.2)
        else:
            raise RuntimeError("Test server did not start")
        with (output / "locust.log").open("w") as log:
            subprocess.run([sys.executable, "-m", "locust", "-f", str(root / "03_Application/tests/performance/locustfile.py"),
                            "--headless", "--host", "http://127.0.0.1:8011", "-u", "20", "-r", "20", "-t", "310s",
                            "--csv", str(output / "locust"), "--html", str(output / "locust.html")],
                           env=env, check=True, stdout=log, stderr=subprocess.STDOUT)
    finally:
        server.terminate()
        server.wait(timeout=15)
print((output / "summary.json").read_text())
