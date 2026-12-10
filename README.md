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
.\.venv\Scripts\python.exe 03_Application/src/manage.py test apps.rooms apps.appointments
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



