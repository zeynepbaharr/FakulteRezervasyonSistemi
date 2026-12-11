from django.contrib import admin
from django.urls import path

from apps.accounts import views as accounts
from apps.accounts import verification
from apps.accounts.profile import profile
from apps.rooms import views as rooms
from apps.appointments import views as appointments

urlpatterns = [
    path("eposta-dogrula/", verification.verify, name="verify_email"),
    path("eposta-bekleniyor/", verification.waiting, name="verification_waiting"),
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
    path("kayit/", accounts.register, name="register"),
    path("hesabim/", profile, name="profile"),
    path("cikis/", accounts.sign_out, name="logout"),
    path("", rooms.rooms, name="rooms"),
    path("odalar/<int:room_id>/", rooms.schedule, name="schedule"),
    path("rezervasyonlarim/", rooms.history, name="history"),
    path("rezervasyonlarim/<int:pk>/iptal/", rooms.cancel_booking, name="cancel"),
]
