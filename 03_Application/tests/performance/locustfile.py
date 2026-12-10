import os
import re
from datetime import datetime, timedelta
from itertools import cycle
from zoneinfo import ZoneInfo

from locust import HttpUser, between, task
from locust.exception import StopUser

users = cycle(range(20))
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
        self.client.post("/giris/", {
            "csrfmiddlewaretoken": self.token(login), "email": f"load-{index}@example.test",
            "password": os.environ["LOAD_PASSWORD"],
        }, name="Giriş")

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
        self.client.post(booking[0], {"csrfmiddlewaretoken": self.token(history)}, name="Rezervasyon iptal")

