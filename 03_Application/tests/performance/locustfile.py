import os
import re
import json
import time
from pathlib import Path
from datetime import datetime, timedelta
from itertools import cycle
from zoneinfo import ZoneInfo

from locust import HttpUser, between, events, task
from locust.exception import StopUser

users = cycle(range(20))
started = None
peak_users = 0
token_pattern = re.compile(r'name="csrfmiddlewaretoken" value="([^"]+)"')
reservation_pattern = re.compile(r'/rezervasyonlarim/(\d+)/iptal/')


class StudentLoad(HttpUser):
    wait_time = between(1, 2)

    @staticmethod
    def token(response):
        match = token_pattern.search(response.text)
        if match is None:
            raise StopUser()
        return match[1]

    def on_start(self):
        index = next(users)
        self.room = index + 1
        login = self.client.get("/giris/", name="Giriş formu")
        with self.client.post("/giris/", {
            "csrfmiddlewaretoken": self.token(login), "email": f"load-{index}@example.test",
            "password": os.environ["LOAD_PASSWORD"],
        }, name="Giriş", catch_response=True) as response:
            if "Çalışma odaları</h1>" not in response.text:
                response.failure("Sentetik test hesabı giriş yapamadı.")
                raise StopUser()

    @task
    def reserve_and_cancel(self):
        day = (datetime.now(ZoneInfo("Europe/Istanbul")).date() + timedelta(days=1)).isoformat()
        url = f"/odalar/{self.room}/"
        calendar = self.client.get(url, params={"day": day}, name="Oda takvimi")
        with self.client.post(url, {
            "csrfmiddlewaretoken": self.token(calendar), "day": day,
            "hour": 10, "duration": 1, "kind": "individual",
        }, name="Rezervasyon oluştur", catch_response=True) as history:
            booking = reservation_pattern.search(history.text)
            if booking is None:
                history.failure("Rezervasyon iptal bağlantısı görüntülenmedi.")
                return
        with self.client.post(booking[0], {"csrfmiddlewaretoken": self.token(history)}, name="Rezervasyon iptal", catch_response=True) as response:
            if "Rezervasyon iptal edildi." not in response.text:
                response.failure("Rezervasyonun iptali doğrulanamadı.")


@events.spawning_complete.add_listener
def load_started(user_count, **kwargs):
    global started, peak_users
    started = time.monotonic()
    peak_users = user_count


@events.quitting.add_listener
def evaluate(environment, **kwargs):
    elapsed = time.monotonic() - started if started else 0
    endpoints = {}
    for method, name in [("GET", "Oda takvimi"), ("POST", "Rezervasyon oluştur")]:
        stats = environment.stats.get(name, method)
        endpoints[name] = {"requests": stats.num_requests, "failures": stats.num_failures,
                           "p95_ms": stats.get_response_time_percentile(0.95)}
    passed = peak_users >= 20 and elapsed >= 300 and environment.stats.total.num_failures == 0 and all(
        s["requests"] > 0 and s["p95_ms"] <= 2000 for s in endpoints.values()
    )
    result = {"users": peak_users, "seconds_after_spawn": round(elapsed, 2), "endpoints": endpoints,
              "total_requests": environment.stats.total.num_requests, "total_failures": environment.stats.total.num_failures,
              "total_p95_ms": environment.stats.total.get_response_time_percentile(0.95), "passed": passed}
    output = os.environ.get("LOAD_RESULT_PATH")
    if output:
        Path(output).write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    if not passed:
        environment.process_exit_code = 1

