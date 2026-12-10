from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import reverse_lazy
from django.views.generic import TemplateView

from apps.accounts import email_views
from apps.accounts.profile import profile
from apps.accounts.forms import CampusSetPasswordForm, VerifiedPasswordResetForm
from django.urls import path

from apps.accounts import views as accounts
from apps.rooms import views as rooms
from apps.appointments import views as appointments

urlpatterns = [
    path("yonetim/", admin.site.urls),
    path("akademisyenler/", appointments.academics, name="academics"),
    path("akademisyenler/<int:pk>/", appointments.availability, name="availability"),
    path("randevu/<int:block_id>/<int:stamp>/", appointments.book, name="appointment_book"),
    path("randevularim/", appointments.history, name="appointment_history"),
    path("randevularim/<int:pk>/iptal/", appointments.cancel, name="appointment_cancel"),
    path("akademisyen-paneli/", appointments.panel, name="academic_panel"),
    path("ofis-saati/ekle/", appointments.block_form, name="block_add"),
    path("ofis-saati/<int:pk>/duzenle/", appointments.block_form, name="block_edit"),
    path("ofis-saati/<int:pk>/kaldir/", appointments.remove_block, name="block_remove"),
    path("talep/<int:pk>/<str:decision>/", appointments.decide, name="appointment_decide"),
    path("giris/", accounts.sign_in, name="login"),
    path("kayit/", email_views.register, name="register"),
    path("eposta-dogrula/<str:token>/", email_views.verify_email, name="verify_email"),
    path("eposta-dogrulama/gonderildi/", email_views.email_feature(TemplateView.as_view(
        template_name="accounts/account_notice.html",
        extra_context={"title": "E-posta adresinizi kontrol edin",
                       "description": "Adres kayda uygunsa e-postanıza bağlantı gönderilir. Yeni bağlantı istemek için öğrenci kayıt sayfasına dönün."},
    )), name="verification_sent"),
    path("sifremi-unuttum/", email_views.email_feature(auth_views.PasswordResetView.as_view(
        form_class=VerifiedPasswordResetForm, template_name="accounts/account_form.html",
        extra_context={"title": "Şifremi unuttum", "description": "Hesabınıza ait e-posta adresini girin."},
        email_template_name="accounts/password_reset_email.txt",
        subject_template_name="accounts/password_reset_subject.txt",
    )), name="password_reset"),
    path("sifremi-unuttum/gonderildi/", email_views.email_feature(auth_views.PasswordResetDoneView.as_view(
        template_name="accounts/account_notice.html",
        extra_context={"title": "E-posta adresinizi kontrol edin",
                       "description": "Bu adrese bağlı etkin bir hesap varsa sıfırlama bağlantısı gönderilir."},
    )), name="password_reset_done"),
    path("sifre-yenile/<uidb64>/<token>/", email_views.email_feature(auth_views.PasswordResetConfirmView.as_view(
        form_class=CampusSetPasswordForm, template_name="accounts/account_form.html",
        extra_context={"title": "Yeni şifre belirle"},
        success_url=reverse_lazy("password_reset_complete"),
    )), name="password_reset_confirm"),
    path("sifre-yenile/tamamlandi/", email_views.email_feature(auth_views.PasswordResetCompleteView.as_view(
        template_name="accounts/account_notice.html",
        extra_context={"title": "Şifreniz güncellendi",
                       "description": "Yeni şifrenizle giriş yapabilirsiniz."},
    )), name="password_reset_complete"),
    path("hesabim/", profile, name="profile"),
    path("cikis/", accounts.sign_out, name="logout"),
    path("", rooms.rooms, name="rooms"),
    path("odalar/<int:room_id>/", rooms.schedule, name="schedule"),
    path("rezervasyonlarim/", rooms.history, name="history"),
    path("rezervasyonlarim/<int:pk>/iptal/", rooms.cancel_booking, name="cancel"),
]
