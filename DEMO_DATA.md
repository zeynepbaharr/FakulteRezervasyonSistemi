# Sunum verileri — Aşama 3.2

Kişiler, e-postalar, odalar ve görüşme konuları kurgusaldır. Hiçbir kişi üniversite personeli/öğrencisi olarak tanıtılmaz; oda adları gerçek mekân iddiası değildir. Teknoloji, Orman ve Ziraat fakülteleri gerçek akademik birim adlarıdır: [ISUBÜ birim kalite komisyonları](https://kalite.isparta.edu.tr/tr/komisyonlar/birim-kalite-komisyonlari-12440s.html), 10.12.2026 tarihinde doğrulandı. Otomatik test fixture'ları değiştirilmedi.

`seed_demo` yalnız DEBUG modunda, adı `campus-demo-` ile başlayan ayrı SQLite dosyasında çalışır. Diğer hesaplar varsa tüm işlem reddedilir. Kayıtlar transaction içinde oluşturulur; tekrar çalıştırma mevcut şifreleri, adları ve durumları değiştirmez. Tarih geçmişse eski işlemleri ileri taşımaz; yeni tarihli sunum gerektiğinde yeni ayrı dosya kullanın. Eski sunum dosyalarını veya gerçek kullanıcı verilerini silmeyin. Bu komut normal kayıt/doğrulama akışına dokunmaz; yalnız izole kurgusal hesaplar doğrulanmış başlatılır.

```sh
export DJANGO_DEBUG=1
export SQLITE_PATH=/private/tmp/campus-demo-ui32.sqlite3
export STUDENT_EMAIL_DOMAIN=students.example.test
# CAMPUS_DEMO_PASSWORD değişkenini yerel ortamda en az 12 karakter olarak ayarlayın; Git'e yazmayın.
.venv314/bin/python 03_Application/src/manage.py migrate
.venv314/bin/python 03_Application/src/manage.py seed_demo
.venv314/bin/python 03_Application/src/manage.py runserver 127.0.0.1:8000 --noreload
```

Bu oturumdaki girişler: öğrenci `elif@students.example.test`, akademisyen `deniz@example.test`, yönetici `ece@example.test`. Oluşturulan rastgele parola yalnız `/private/tmp/faculty-audit/ui32-credentials.json` özel yerel dosyasında tutulur; repoya eklenmez. Önceki demo veritabanı korunmuştur.
