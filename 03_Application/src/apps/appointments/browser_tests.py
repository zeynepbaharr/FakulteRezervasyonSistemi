import os
from datetime import time, timedelta
from unittest.mock import patch

from django.conf import settings
from django.core import mail
from django.test import override_settings
from django.contrib.staticfiles.testing import StaticLiveServerTestCase
from django.urls import reverse
from django.utils import timezone
from playwright.sync_api import expect, sync_playwright

from apps.accounts.models import User
from apps.appointments.services import save_block
from apps.rooms.models import Faculty, Room

PASSWORD = "SyntheticTest42"


class CampusBrowserTests(StaticLiveServerTestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        # Playwright's synchronous driver keeps an event loop on this test thread.
        cls.enterClassContext(patch.dict(os.environ, {"DJANGO_ALLOW_ASYNC_UNSAFE": "true"}))
        playwright = sync_playwright().start()
        cls.addClassCleanup(playwright.stop)
        cls.browser = playwright.chromium.launch(executable_path=os.getenv("PLAYWRIGHT_BROWSER_PATH"))
        cls.addClassCleanup(cls.browser.close)

    def setUp(self):
        self.faculty = Faculty.objects.create(name="Örnek Fakülte")
        self.room = Room.objects.create(faculty=self.faculty, name="Örnek Oda", capacity=6)
        self.student = User.objects.create_user(
            "system-student", email=f"system-student@{settings.STUDENT_EMAIL_DOMAIN}", password=PASSWORD,
        )
        self.academic = User.objects.create_user(
            "system-academic", email="academic@example.test", password=PASSWORD,
            role=User.Role.ACADEMIC, faculty=self.faculty, first_name="Test", last_name="Akademisyeni",
        )
        self.tomorrow = timezone.localdate() + timedelta(days=1)
        self.page = self.browser.new_page()
        self.addCleanup(self.page.close)

    def open(self, name, *args):
        self.page.goto(self.live_server_url + reverse(name, args=args))

    def login(self, user):
        self.open("login")
        self.page.locator("#id_email").fill(user.email)
        self.page.locator("#id_password").fill(PASSWORD)
        self.page.get_by_role("button", name="Giriş yap").click()

    def book_room(self):
        self.open("schedule", self.room.pk)
        self.page.locator("#id_day").last.fill(self.tomorrow.isoformat())
        self.page.locator("#id_hour").select_option("10")
        self.page.get_by_role("button", name="Rezervasyonu oluştur").click()

    def request_appointment(self):
        save_block(self.academic, self.tomorrow, time(14), time(15))
        self.open("availability", self.academic.pk)
        self.page.get_by_role("link", name="Talep et").first.click()
        self.page.locator("#id_topic").fill("Ders projesi hakkında görüşme")
        self.page.get_by_role("button", name="Talebi gönder").click()

    @override_settings(EMAIL_ACCOUNT_FLOWS=True)
    def test_system_01_student_registers(self):
        self.open("register")
        self.page.locator("#id_email").fill(f"new-browser@{settings.STUDENT_EMAIL_DOMAIN}")
        expect(self.page.locator("#id_password")).to_have_count(0)
        self.page.get_by_role("button", name="Doğrulama e-postası gönder").click()
        expect(self.page.get_by_role("heading", name="E-posta adresinizi kontrol edin")).to_be_visible()
        link = next(line for line in mail.outbox[-1].body.splitlines() if line.startswith("http"))
        self.page.goto(link)
        self.page.locator("#id_first_name").fill("Örnek")
        self.page.locator("#id_last_name").fill("Öğrenci")
        self.page.locator("#id_password").fill(PASSWORD)
        self.page.locator("#id_confirm_password").fill(PASSWORD)
        self.page.get_by_role("button", name="Devam et").click()
        expect(self.page.get_by_role("heading", name="Hoş geldiniz")).to_be_visible()

    def test_system_02_student_login_and_logout(self):
        self.login(self.student)
        expect(self.page.get_by_role("heading", name="Çalışma odaları")).to_be_visible()
        self.page.get_by_role("button", name="Çıkış").click()
        expect(self.page.get_by_role("heading", name="Hoş geldiniz")).to_be_visible()

    def test_system_03_room_calendar(self):
        self.login(self.student)
        self.page.get_by_role("link", name=self.room.name).click()
        expect(self.page.locator(".slots li")).to_have_count(14)

    def test_system_04_room_reservation(self):
        self.login(self.student)
        self.book_room()
        expect(self.page.get_by_text("Rezervasyon oluşturuldu.", exact=False)).to_be_visible()

    def test_system_05_student_cancels_reservation(self):
        self.login(self.student)
        self.book_room()
        self.page.once("dialog", lambda dialog: dialog.accept())
        self.page.get_by_role("button", name="İptal et").click()
        expect(self.page.get_by_text("İptal edildi", exact=True)).to_be_visible()

    def test_system_06_academic_creates_office_hours(self):
        self.login(self.academic)
        self.page.get_by_role("link", name="Ofis saati ekle").click()
        self.page.locator("#id_day").fill(self.tomorrow.isoformat())
        self.page.locator("#id_start").fill("14:00")
        self.page.locator("#id_end").fill("15:00")
        self.page.get_by_role("button", name="Kaydet").click()
        expect(self.page.get_by_text("Ofis saati kaydedildi.")).to_be_visible()

    def test_system_07_student_requests_appointment(self):
        self.login(self.student)
        self.request_appointment()
        expect(self.page.get_by_text("Talep edildi", exact=True)).to_be_visible()

    def test_system_08_academic_approves_appointment(self):
        self.login(self.student)
        self.request_appointment()
        self.page.get_by_role("button", name="Çıkış").click()
        self.login(self.academic)
        self.page.get_by_role("button", name="Onayla").click()
        expect(self.page.get_by_text("Onaylandı", exact=True)).to_be_visible()


    def test_calendar_selection_copies_date_and_hour(self):
        self.login(self.student)
        self.open("schedule", self.room.pk)
        self.page.locator("#calendar_day").fill(self.tomorrow.isoformat())
        self.page.get_by_role("button", name="Göster", exact=True).click()
        self.page.locator("#id_day").fill(timezone.localdate().isoformat())
        self.page.get_by_role("button", name="10:00 saatini seç").click()
        expect(self.page.locator("#id_day")).to_have_value(self.tomorrow.isoformat())
        expect(self.page.locator("#id_hour")).to_have_value("10")


    def test_profile_and_password_change_on_mobile(self):
        self.page.set_viewport_size({"width": 390, "height": 844})
        self.login(self.student)
        self.page.get_by_role("button", name="Menü", exact=True).click()
        self.page.get_by_role("link", name="Hesabım").click()
        expect(self.page.get_by_role("heading", name="Hesabım")).to_be_visible()
        self.assertTrue(self.page.evaluate("document.documentElement.scrollWidth <= innerWidth"))
        self.page.locator("#id_first_name").fill("Deneme")
        self.page.get_by_role("button", name="Bilgileri kaydet").click()
        expect(self.page.get_by_text("Profil bilgileriniz güncellendi.")).to_be_visible()
        self.page.locator("#id_old_password").fill(PASSWORD)
        self.page.locator("#id_new_password1").fill("NewSynthetic42")
        self.page.locator("#id_new_password2").fill("NewSynthetic42")
        self.page.get_by_role("button", name="Şifreyi güncelle").click()
        expect(self.page.get_by_text("Şifreniz güncellendi.")).to_be_visible()
        expect(self.page.get_by_role("heading", name="Hesabım")).to_be_visible()
