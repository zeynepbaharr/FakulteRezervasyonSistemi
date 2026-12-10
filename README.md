# Fakülte Çalışma Odası ve Akademisyen Randevu Sistemi

Öğrenciler çalışma odası rezerve edebilir ve akademisyenlerden randevu talep edebilir. Akademisyenler ofis saatlerini ve taleplerini yönetir. Yöneticiler fakülte, oda ve hesapları yönetip rezervasyonları fakülteye ve tarihe göre izleyebilir.

## Yerel kurulum

PowerShell ve Python 3.12 kullanın.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r 03_Application/requirements.txt
$env:DJANGO_DEBUG = '1'
.\.venv\Scripts\python.exe 03_Application/src/manage.py migrate
.\.venv\Scripts\python.exe 03_Application/src/manage.py seed_demo
.\.venv\Scripts\python.exe 03_Application/src/manage.py createsuperuser
.\.venv\Scripts\python.exe 03_Application/src/manage.py runserver
```

Öğrenci akışı için [kayıt ekranını](http://127.0.0.1:8000/kayit/) açın. Akademisyen akışı için [yönetim panelinde](http://127.0.0.1:8000/yonetim/) bir fakülteye bağlı akademisyen hesabı oluşturun. Bu hesapla giriş yapıp gelecekteki bir ofis saati ekleyin. Varsayılan öğrenci e-posta uzantısı `isparta.edu.tr` şeklindedir. Gerekirse `STUDENT_EMAIL_DOMAIN` ortam değişkenini ayarlayın.

Yerel çalışma varsayılan olarak SQLite kullanır. PostgreSQL için `POSTGRES_DB`, `POSTGRES_USER`, `POSTGRES_PASSWORD`, gerektiğinde `POSTGRES_HOST` ve `POSTGRES_PORT` ortam değişkenlerini ayarlayıp geçişleri çalıştırın. Django hata ayıklama modu dışında `DJANGO_SECRET_KEY` gerekir.

## Testleri çalıştırma

```powershell
$env:DJANGO_DEBUG = '1'
.\.venv\Scripts\python.exe 03_Application/src/manage.py test apps.accounts apps.rooms apps.appointments
```

Eş zamanlı rezervasyon testi yalnızca PostgreSQL üzerinde çalışır. Aynı test komutunu PostgreSQL ayarlarıyla çalıştırabilirsiniz. GitHub Actions iş akışı da testleri PostgreSQL 16 ile çalıştıracak şekilde yapılandırılmıştır.

## Raporlar

- [Yazılım test planı](02_Test_Planning/Software_Test_Plan.pdf)
- [Risk analizi](02_Test_Planning/Risk_Analysis.xlsx)
- [Test senaryoları](02_Test_Planning/Test_Cases.xlsx)
- [İzlenebilirlik matrisi](02_Test_Planning/Traceability_Matrix.xlsx)
- [Teslim kontrol listesi](DELIVERABLE_CHECKLIST.md)

## v0.1 gereksinim taslağındaki açık kararlar

Ofis saati düzenleme mevcut bir randevunun dilimini kaldırıyorsa değişiklik reddedilir. Başlamış bloklar değiştirilemez veya kaldırılamaz. Gelecekteki blok kaldırıldığında bekleyen ve onaylanmış randevular iptal edilir. Geçmiş rezervasyonu olan oda, geçmiş kayıtları korumak için arşivlenir. Hesap pasifleştirme mevcut rezervasyonları ve randevuları korur.

PostgreSQL eş zamanlılık, performans, tarayıcı testleri ve bağımsız kabul henüz bekliyor.




## Teslim kanıtları ve sürümler

- [Özel proje deposu](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi)
- [v1.0 teknik başlangıç sürümü](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/tree/v1.0)
- Teknik düzeltme ve doğrulama otomasyonu commit’i `64e87425330241745bbe37dd2ed06e2aae912c07`
- [Başarılı PostgreSQL CI](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/actions/runs/48521504744)
- [BUG-01 düzeltme öncesi başarısız CI](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/actions/runs/48520947773)
- [Gereksinimler](01_Requirements/), [statik analiz](04_Static_Verification/), [dinamik testler](05_Dynamic_Testing/), [bağımsız kabul formu](06_Validation/), [hata ve regresyon](07_Defect_Management/), [final değerlendirme](08_Final_Assessment/)
- [Ekip ve bağımsız değerlendirici adımları](08_Final_Assessment/TEAM_HANDOFF.md)

Araçlar Python 3.12, Django 5.2.20, PostgreSQL 16, SQLite, Coverage.py 7.18.0, Playwright 1.65.3, Ruff 0.17.6, Radon 6.0.1, Bandit 1.9.4 ve Locust 2.48.0. Django BSD-3-Clause, Psycopg LGPL-3.0, Playwright ve Locust Apache-2.0, Ruff MIT, Radon MIT, Bandit Apache-2.0 ve Coverage.py Apache-2.0 lisanslarıyla dağıtılır. Giriş görseli ImageGen ile proje için oluşturuldu.

Tarayıcı testini tekrar çalıştırmak için geliştirme bağımlılıklarını yükleyin ve Chromium kurun.

```powershell
.\.venv\Scripts\python.exe -m pip install -r 03_Application/requirements-dev.txt
.\.venv\Scripts\python.exe -m playwright install chromium
.\.venv\Scripts\python.exe 03_Application/src/manage.py test apps.appointments.browser_tests
```

- [v1.1 teknik teslim etiketi](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/tree/v1.1)
- [FR-17 dahil 45 testin geçtiği PostgreSQL CI](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/actions/runs/48522682304)
- [Beş dakikalık PostgreSQL yük testi](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/actions/runs/48521504872)

## E-posta ve yetkili hesaplar

İşveren SRS v0.1 belgesinin Tablo 2 kapsamına göre öğrenci, okul e-postası ve şifreyle doğrudan kayıt olur. E-posta doğrulama ve şifre sıfırlama varsayılan olarak kapalıdır. Bu ek akışları denemek için uygulamayı başlatmadan önce `EMAIL_ACCOUNT_FLOWS=1` ayarlayın. Açıkken öğrenci 24 saatlik doğrulama bağlantısını kullanarak kaydını tamamlar ve giriş ekranı bir saatlik şifre sıfırlama bağlantısı sunar.

İlk yönetici hesabını kurulum sırasında `createsuperuser` ile açın. Ardından yönetim panelinde **Akademisyen ekle** kısayolunu kullanın. Aynı formdaki Hesap türü alanından akademisyen veya yönetici hesabı seçilebilir. Yönetici türünü yalnızca süper kullanıcı oluşturabilir. Akademisyen hesabı için bağlı fakülte seçilir.

Yerel hata ayıklama ortamında e-posta çıktısı Django sunucu konsoluna yazılır. Gerçek gönderim için uygulamayı başlatmadan önce `EMAIL_HOST`, `EMAIL_PORT`, `EMAIL_HOST_USER`, `EMAIL_HOST_PASSWORD`, `EMAIL_USE_TLS` ve `DEFAULT_FROM_EMAIL` ayarlarını kurumun SMTP bilgileriyle belirleyin. E-posta bağlantıları için kullanıcının erişebildiği ve `DJANGO_ALLOWED_HOSTS` içinde tanımlı sunucu adresini kullanın.

Tüm roller **Hesabım** ekranından ad ve soyadını güncelleyebilir. Şifre değiştirmek için mevcut şifre gerekir. E-posta ve rol bilgileri hesap sayfasında görüntülenir.
