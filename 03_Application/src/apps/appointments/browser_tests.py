import os
from pathlib import Path
from datetime import time, timedelta
from unittest.mock import patch

from django.conf import settings
from django.contrib.staticfiles.testing import StaticLiveServerTestCase
from django.urls import reverse
from django.utils import timezone
from playwright.sync_api import expect, sync_playwright

from apps.accounts.models import User
from apps.appointments.services import save_block
from apps.rooms.models import Faculty, Room
from apps.rooms.services import reserve

PASSWORD = "SyntheticTest42"


class CampusBrowserTests(StaticLiveServerTestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        # Playwright's synchronous driver keeps an event loop on this test thread.
        cls.enterClassContext(patch.dict(os.environ, {"DJANGO_ALLOW_ASYNC_UNSAFE": "true"}))
        playwright = sync_playwright().start()
        cls.addClassCleanup(playwright.stop)
        cls.browser_kind = os.getenv("PLAYWRIGHT_BROWSER", "chromium")
        cls.browser = getattr(playwright, cls.browser_kind).launch(executable_path=os.getenv("PLAYWRIGHT_BROWSER_PATH"))
        cls.addClassCleanup(cls.browser.close)
        print(f"Browser: {cls.browser_kind} {cls.browser.version}")

    def setUp(self):
        self.faculty = Faculty.objects.create(name="Örnek Fakülte")
        self.room = Room.objects.create(faculty=self.faculty, name="Örnek Oda", capacity=6)
        self.student = User.objects.create_user(
            "system-student", email=f"system-student@{settings.STUDENT_EMAIL_DOMAIN}", password=PASSWORD,
         email_verified=True)
        self.academic = User.objects.create_user(
            "system-academic", email="academic@example.test", password=PASSWORD,
            role=User.Role.ACADEMIC, faculty=self.faculty, first_name="Test", last_name="Akademisyeni",
         email_verified=True)
        self.tomorrow = timezone.localdate() + timedelta(days=1)
        self.admin = User.objects.create_superuser("system-admin", email="system-admin@example.test", password=PASSWORD)
        self.page = self.browser.new_page(viewport={"width": 1366, "height": 768}, locale="tr-TR", timezone_id="Europe/Istanbul", color_scheme=os.getenv("PLAYWRIGHT_COLOR_SCHEME", "light"))
        self.addCleanup(self.page.close)

    def open(self, name, *args):
        self.page.goto(self.live_server_url + reverse(name, args=args))

    def login(self, user, password=PASSWORD):
        self.open("login")
        self.page.locator("#id_email").fill(user.email)
        self.page.locator("#id_password").fill(password)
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

    def test_system_01_student_registers(self):
        self.open("register")
        self.page.locator("#id_first_name").fill("Örnek")
        self.page.locator("#id_last_name").fill("Öğrenci")
        self.page.locator("#id_email").fill(f"new-browser@{settings.STUDENT_EMAIL_DOMAIN}")
        self.page.locator("#id_password").fill(PASSWORD)
        self.page.get_by_role("button", name="Öğrenci kaydı").click()
        expect(self.page.get_by_role("heading", name="E-posta doğrulama")).to_be_visible()

    def test_system_02_student_login_and_logout(self):
        self.login(self.student)
        expect(self.page.get_by_role("heading", name="Çalışma odaları")).to_be_visible()
        self.logout()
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
        expect(self.page.locator(".record-card").get_by_text("İptal edildi", exact=True)).to_be_visible()

    def test_system_06_academic_creates_office_hours(self):
        self.login(self.academic)
        self.page.get_by_role("link", name="Ofis saati ekle").click()
        expect(self.page.get_by_role("heading", name="Ofis saati ekle", exact=True)).to_be_visible()
        self.page.locator("#id_day").fill(self.tomorrow.isoformat())
        self.page.locator("#id_start").fill("14:00")
        self.page.locator("#id_end").fill("15:00")
        self.page.get_by_role("button", name="Kaydet").click()
        expect(self.page.get_by_text("Ofis saati kaydedildi.")).to_be_visible()

    def test_system_07_student_requests_appointment(self):
        self.login(self.student)
        self.request_appointment()
        expect(self.page.locator(".record-card").get_by_text("Talep edildi", exact=True)).to_be_visible()

    def test_system_08_academic_approves_appointment(self):
        self.login(self.student)
        self.request_appointment()
        self.logout()
        self.login(self.academic)
        self.page.goto(self.live_server_url + reverse("academic_panel") + "?section=pending")
        self.page.get_by_role("button", name="Onayla").click()
        self.page.goto(self.live_server_url + reverse("academic_panel") + "?section=history")
        expect(self.page.get_by_text("Onaylandı", exact=True)).to_be_visible()

    def capture(self, name):
        directory = os.environ.get("BROWSER_EVIDENCE_DIR")
        if directory:
            Path(directory).mkdir(parents=True, exist_ok=True)
            self.page.screenshot(path=str(Path(directory) / f"{self.browser_kind}-{name}.png"), full_page=True)

    def check_layout(self):
        self.assertEqual(self.page.evaluate("getComputedStyle(document.documentElement).colorScheme"), "light")
        self.assertEqual(self.page.evaluate("getComputedStyle(document.documentElement).getPropertyValue('--primary').trim()"), "#2563EB")
        self.assertTrue(self.page.evaluate("document.documentElement.scrollWidth <= window.innerWidth + 1"))
        duplicates = self.page.evaluate("""() => {
            const ids = [...document.querySelectorAll('[id]')].map(e => e.id);
            return ids.filter((id, i) => ids.indexOf(id) !== i);
        }""")
        self.assertEqual(duplicates, [])
        unlabeled = self.page.evaluate("""() => [...document.querySelectorAll('main input:not([type=hidden]), main select, main textarea')]
            .filter(e => !e.getAttribute('aria-label') && !document.querySelector(`label[for="${e.id}"]`)).map(e => e.id)""")
        self.assertEqual(unlabeled, [])

    def test_system_09_cancel_confirmation_can_be_declined(self):
        self.login(self.student)
        self.book_room()
        self.page.once("dialog", lambda dialog: dialog.dismiss())
        self.page.get_by_role("button", name="İptal et").click()
        expect(self.page.locator(".record-card").get_by_text("Aktif", exact=True)).to_be_visible()
        self.assertEqual(self.page.locator('[aria-busy="true"]').count(), 0)

    def test_system_10_admin_closure_requires_counted_confirmation(self):
        reserve(self.student.pk, self.room.pk, self.tomorrow, 10, 1, "individual", None)
        self.login(self.admin)
        self.open("admin:rooms_room_changelist")
        self.page.locator('input[name="_selected_action"]').check()
        self.page.locator('select[name="action"]').select_option("close_rooms")
        self.page.locator('button[name="index"]').click()
        expect(self.page.get_by_text("1 aktif rezervasyon", exact=True)).to_be_visible()
        self.room.refresh_from_db()
        self.assertTrue(self.room.is_open)
        self.capture("e07-close-confirmation")
        self.page.get_by_role("button", name="Onayla ve odaları kapat").click()
        self.room.refresh_from_db()
        self.assertFalse(self.room.is_open)

    def test_system_11_team_capacity_and_live_summary(self):
        self.login(self.student)
        self.open("schedule", self.room.pk)
        self.page.locator("#id_day").fill(self.tomorrow.isoformat())
        self.page.locator("#id_kind").select_option("team")
        expect(self.page.locator("#id_people")).to_be_visible()
        self.page.locator("#id_people").fill("6")
        expect(self.page.locator("#booking-summary-text")).to_contain_text("6 kişilik ekip")
        self.page.locator("#id_kind").select_option("individual")
        expect(self.page.locator("#id_people")).to_be_disabled()
        expect(self.page.locator("#booking-summary-text")).to_contain_text("Bireysel, 1 kişi")

    def test_system_12_all_screens_desktop_and_mobile(self):
        block = save_block(self.academic, self.tomorrow, time(14), time(15))
        for width in [1366, 1920, 768, 390]:
            self.page.set_viewport_size({"width": width, "height": 1080 if width == 1920 else 768})
            self.open("login")
            self.check_layout()
            self.capture(f"e01-login-{width}")
            self.open("register")
            self.check_layout()
            self.capture(f"e01-register-{width}")
            self.login(self.student)
            for name, args, label in [
                ("rooms", [], "e02-rooms"), ("schedule", [self.room.pk], "e03-schedule"),
                ("history", [], "e04-reservations-empty"), ("profile", [], "profile-student"), ("appointment_history", [], "e04-appointments-empty"),
                ("academics", [], "e05-academics"), ("availability", [self.academic.pk], "e05-availability"),
                ("appointment_book", [block.pk, int(block.starts_at.timestamp())], "e05-request"),
            ]:
                self.open(name, *args)
                self.check_layout()
                self.capture(f"{label}-{width}")
            self.logout()
            self.login(self.academic)
            for name, args, label in [("academic_panel", [], "e06-panel"), ("profile", [], "profile-academic"), ("block_add", [], "e06-block-add"), ("block_edit", [block.pk], "e06-block-edit")]:
                self.open(name, *args)
                self.check_layout()
                self.capture(f"{label}-{width}")
            self.logout()
            self.login(self.admin)
            for name, label in [("admin:index", "e07-index"), ("profile", "profile-admin"), ("admin:rooms_room_changelist", "e07-rooms"),
                                ("admin:rooms_reservation_changelist", "e07-reservations"), ("admin:accounts_user_changelist", "e07-accounts")]:
                self.open(name)
                self.assertTrue(self.page.evaluate("document.documentElement.scrollWidth <= window.innerWidth + 1"))
                self.capture(f"{label}-{width}")
            for name, args, label in [
                ("admin:rooms_faculty_changelist", [], "e07-faculties"),
                ("admin:rooms_faculty_add", [], "e07-faculty-add"),
                ("admin:rooms_faculty_change", [self.faculty.pk], "e07-faculty-edit"),
                ("admin:rooms_faculty_delete", [self.faculty.pk], "e07-faculty-protected-delete"),
                ("admin:rooms_room_add", [], "e07-room-add"),
                ("admin:rooms_room_change", [self.room.pk], "e07-room-edit"),
                ("admin:accounts_user_add", [], "e07-academic-add"),
                ("admin:accounts_user_change", [self.academic.pk], "e07-academic-edit"),
                ("admin:auth_group_changelist", [], "e07-groups"),
                ("admin:password_change", [], "e07-admin-password"),
            ]:
                self.open(name, *args)
                expect(self.page.locator("#content h1")).to_be_visible()
                self.assertNotIn("Traceback", self.page.content())
                self.assertTrue(self.page.evaluate("document.documentElement.scrollWidth <= window.innerWidth + 1"))
                clipped = self.page.locator('.form-row input:not([type=hidden]), .form-row select, .form-row textarea').evaluate_all("""fields => fields.filter(e => {
                    const r=e.getBoundingClientRect(), p=e.closest('.form-row').getBoundingClientRect();
                    return r.width && (r.right > p.right + 1 || r.left < p.left - 1);
                }).map(e => e.id)""")
                self.assertEqual(clipped, [])
                if name == "admin:accounts_user_add":
                    expect(self.page.get_by_role("heading", name="Akademisyen hesabı ekle", exact=True)).to_be_visible()
                    expect(self.page.locator("#id_faculty")).to_have_attribute("required", "")
                    expect(self.page.locator('[name="account_role"], [name="is_superuser"]')).to_have_count(0)
                self.capture(f"{label}-{width}")
            self.page.context.clear_cookies()

    def test_system_13_keyboard_skip_link_and_focus(self):
        self.open("login")
        self.page.keyboard.press("Tab")
        expect(self.page.get_by_role("link", name="İçeriğe geç")).to_be_focused()
        self.page.keyboard.press("Enter")
        expect(self.page.locator("#main-content")).to_be_focused()
        self.page.keyboard.press("Tab")
        focused = self.page.locator(":focus")
        self.assertNotEqual(focused.evaluate("e => getComputedStyle(e).outlineStyle"), "none")

    def test_system_14_closed_room_has_no_booking_submit(self):
        self.room.is_open = False
        self.room.save()
        self.login(self.student)
        self.open("schedule", self.room.pk)
        expect(self.page.get_by_text("Bu oda şu anda kapalı.")).to_be_visible()
        expect(self.page.get_by_role("button", name="Rezervasyonu oluştur")).to_have_count(0)
        expect(self.page.locator(".slots li .state")).to_have_text(["Kapalı"] * 14)

    def test_system_15_reject_and_cancel_appointment(self):
        self.login(self.student)
        self.request_appointment()
        self.logout()
        self.login(self.academic)
        self.page.goto(self.live_server_url + reverse("academic_panel") + "?section=pending")
        self.page.get_by_role("button", name="Reddet").click()
        self.page.goto(self.live_server_url + reverse("academic_panel") + "?section=history")
        expect(self.page.get_by_text("Reddedildi", exact=True)).to_be_visible()
        self.logout()
        self.login(self.student)
        self.open("availability", self.academic.pk)
        self.page.get_by_role("link", name="Talep et").first.click()
        self.page.locator("#id_topic").fill("Yeni görüşme talebi konusu")
        expect(self.page.locator("#topic-count")).to_contain_text("/ 200 karakter")
        self.page.get_by_role("button", name="Talebi gönder").click()
        self.page.once("dialog", lambda dialog: dialog.accept())
        self.page.get_by_role("button", name="İptal et").click()
        expect(self.page.locator(".record-card").get_by_text("İptal edildi", exact=True)).to_be_visible()


    def logout(self):
        menu = self.page.get_by_role("button", name="Menü", exact=True)
        if menu.is_visible() and menu.get_attribute("aria-expanded") == "false":
            menu.click()
        self.page.get_by_role("button", name="Çıkış").click()

    def test_calendar_selection_copies_date_and_hour(self):
        self.login(self.student)
        self.open("schedule", self.room.pk)
        self.page.locator("#id_calendar-day").fill(self.tomorrow.isoformat())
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

    def test_email_verification_browser_flow(self):
        import re
        from django.core import mail
        from django.test import override_settings
        with override_settings(DEBUG=True, EMAIL_BACKEND="django.core.mail.backends.locmem.EmailBackend", PUBLIC_APP_URL=self.live_server_url):
            self.open("register")
            self.page.locator("#id_first_name").fill("Sentetik")
            self.page.locator("#id_last_name").fill("Doğrulama")
            email=f"email-browser@{settings.STUDENT_EMAIL_DOMAIN}"
            self.page.locator("#id_email").fill(email)
            self.page.locator("#id_password").fill(PASSWORD)
            self.page.get_by_role("button",name="Öğrenci kaydı").click()
            expect(self.page.get_by_role("heading",name="E-posta doğrulama")).to_be_visible()
            self.capture_sizes("verification-waiting")
            link=re.search(r"https?://\S+",mail.outbox[-1].body)[0]
            self.page.goto(link)
            self.assertNotIn("#",self.page.url)
            self.capture_sizes("verification-confirm")
            self.page.locator("#id_password").fill("OwnerChosen42")
            self.page.locator("#id_password_confirm").fill("OwnerChosen42")
            self.page.get_by_role("button",name="E-posta adresimi doğrula").click()
            expect(self.page.get_by_role("status")).to_contain_text("doğrulandı")
            self.capture_sizes("verification-success")
            self.login(User.objects.get(email=email), "OwnerChosen42")
            expect(self.page.get_by_role("heading",name="Çalışma odaları")).to_be_visible()
            self.page.context.clear_cookies()
            self.page.goto(self.live_server_url + reverse("verify_email") + "#invalid-synthetic-token")
            self.page.locator("#id_password").fill("OwnerChosen42")
            self.page.locator("#id_password_confirm").fill("OwnerChosen42")
            self.page.get_by_role("button", name="E-posta adresimi doğrula").click()
            self.capture_sizes("verification-invalid")

    def test_visual_states_and_error_templates(self):
        from django.template.loader import render_to_string
        from django.test import override_settings
        self.student.first_name = "Uzun ad içeren sentetik öğrenci"
        self.student.last_name = "Erişilebilirlik ve düzen kontrolü"
        self.student.save()
        reserve(self.student.pk, self.room.pk, self.tomorrow, 10, 1, "individual", None)
        for width in [1366, 1920, 768, 390]:
            self.page.set_viewport_size({"width": width, "height": 1080 if width == 1920 else 768})
            self.login(self.student)
            self.open("history")
            self.check_layout()
            self.capture(f"state-reservation-long-name-{width}")
            self.open("schedule", self.room.pk)
            self.page.locator("#id_calendar-day").fill(self.tomorrow.isoformat())
            self.page.get_by_role("button", name="Göster", exact=True).click()
            self.capture(f"state-busy-calendar-{width}")
            self.room.is_open = False
            self.room.save()
            self.open("schedule", self.room.pk)
            self.check_layout()
            self.capture(f"state-closed-room-{width}")
            self.room.is_open = True
            self.room.save()
            with override_settings(DEBUG=False):
                response = self.page.goto(self.live_server_url + reverse("admin:auth_group_changelist"))
                self.assertEqual(response.status, 403)
                self.capture(f"error-403-{width}")
                self.page.goto(self.live_server_url + "/olmayan-sayfa/")
                self.capture(f"error-404-{width}")
            # Isolated browser previews, not claims of a real server failure.
            for template in ["500.html", "403_csrf.html"]:
                html = render_to_string(template, {"request": None})
                self.page.route("**/visual-error-preview", lambda route, request, body=html: route.fulfill(status=200, content_type="text/html", body=body))
                self.page.goto(self.live_server_url + "/visual-error-preview")
                self.check_layout()
                self.capture(f"preview-{template[:-5]}-{width}")
                self.page.unroute("**/visual-error-preview")
            self.page.context.clear_cookies()
            self.open("login")
            self.page.locator("#id_email").fill("missing@example.test")
            self.page.locator("#id_password").fill(PASSWORD)
            self.page.get_by_role("button", name="Giriş yap").click()
            self.capture(f"state-login-error-{width}")

    def capture_sizes(self, label):
        for width in [1366, 1920, 768, 390]:
            self.page.set_viewport_size({"width": width, "height": 1080 if width == 1920 else 768})
            self.check_layout()
            self.capture(f"{label}-{width}")

    def test_admin_combined_filter_form(self):
        self.student.first_name = 'Elif'
        self.student.last_name = 'Aydın'
        self.student.save()
        reserve(self.student.pk, self.room.pk, self.tomorrow, 10, 1, 'individual', None)
        self.login(self.admin)
        self.open('admin:rooms_reservation_changelist')
        before = self.page.url
        self.page.get_by_label('Öğrenci adı soyadı veya oda adı', exact=True).fill('Elif Aydın')
        self.page.get_by_label('Fakülte', exact=True).select_option(str(self.faculty.pk))
        self.page.get_by_label('Başlangıç tarihi', exact=True).fill(str(self.tomorrow))
        self.page.get_by_label('Bitiş tarihi', exact=True).fill(str(self.tomorrow))
        self.page.get_by_label('Durum', exact=True).select_option('active')
        self.assertEqual(self.page.url, before)
        self.page.get_by_role('button', name='Filtrele', exact=True).click()
        expect(self.page.locator('#result_list')).to_contain_text('Elif Aydın')
        self.page.reload()
        expect(self.page.get_by_label('Durum', exact=True)).to_have_value('active')
        expect(self.page.get_by_label('Başlangıç tarihi', exact=True)).to_have_value(str(self.tomorrow))
        self.page.get_by_role('link', name='Detay', exact=True).click()
        expect(self.page.locator('#content')).to_contain_text('Elif Aydın')
        self.open('admin:rooms_reservation_changelist')
        self.page.get_by_label('Durum', exact=True).select_option('cancelled')
        self.page.get_by_role('button', name='Filtrele', exact=True).click()
        expect(self.page.locator('#content')).to_contain_text('0 rezervasyon')
        self.page.get_by_role('link', name='Temizle', exact=True).click()
        expect(self.page.locator('#result_list')).to_contain_text('Elif Aydın')
        for width in [1366, 390]:
            self.page.set_viewport_size({'width': width, 'height': 768})
            for name in ['admin:rooms_reservation_changelist', 'admin:accounts_user_changelist', 'admin:rooms_room_changelist', 'admin:rooms_faculty_changelist']:
                self.open(name)
                self.assertTrue(self.page.evaluate('document.documentElement.scrollWidth <= innerWidth + 1'))
                expect(self.page.locator('.admin-list-controls')).to_be_visible()
                self.capture(f'filters-{name.split(":")[1]}-{width}')
