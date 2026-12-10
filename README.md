# Fakülte Çalışma Odası ve Akademisyen Randevu Sistemi

Django tabanlı Türkçe web uygulaması. Öğrenciler oda rezervasyonu ve akademisyen randevusu oluşturur; akademisyenler ofis saatlerini ve talepleri yönetir; yöneticiler fakülteleri, odaları, hesapları ve rezervasyonları yönetir. Mevcut Django Templates, Django Admin ve SQLite/PostgreSQL mimarisi korunmuştur.

## Güncel doğrulama

10 Aralık 2026, `dilara/proje-iyilestirme`, kod ve test kanıtı `f1cec70`:

- PostgreSQL 18.6: **127 Pass**, hata ve atlama yok. SQLite: **117 Pass, 10 PostgreSQL testi Skip**.
- Chrome for Testing 159.0.8154.6 ve Firefox 159.0: **15’er test Pass**; 1366×768 ve 390×768 ekranlar.
- Coverage.py: **736/764 (%96,34) yürütülebilir satır**, **124/142 (%87,32) dal**. Kapsam ve ölçüm sınırları raporda açıklanır.
- Yük: 30 oda, 1.000 başlangıç rezervasyonu, 20 kullanıcı, hazır kullanıcılardan sonra 309,82 saniye; **10.878 istek, 0 hata**. Takvim p95 **89 ms**, rezervasyon p95 **230 ms**.
- 36 AC ayrı otomatik testle, toplam 93 gereksinim/ölçüt/ekran kimliği izlenebilirlikle eşleşir. FR/NFR yürütme kapsamı **22/23**; NFR-04 gerçek kullanıcı ölçümü yapılmadı.

[Ayrıntılı son değerlendirme](08_Final_Assessment/IMPROVEMENT_ASSESSMENT.md), [güncel RTM](02_Test_Planning/Traceability_Matrix.xlsx), [test kayıtları](02_Test_Planning/Test_Cases.xlsx), [ham kanıtlar](05_Dynamic_Testing/Evidence/Improvement/) ve [kapsam HTML](05_Dynamic_Testing/Coverage_Report/improvement-html/index.html).

## Kurulum ve başlatma

Python 3.12 veya daha yeni, Django 5.2.20 ve mevcut bağımlılıklarla çalışır. Bu bilgisayarın Python 3.12 kurulumu `libexpat` hatası verdiğinden doğrulama Python 3.14.0 ile `.venv314` içinde yapıldı. Aşağıdaki yeni kurulum örneği `.venv` kullanır; hazır yerel ortam için komutlardaki `.venv` yerine `.venv314` yazın.

macOS/Linux:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r 03_Application/requirements.txt -r 03_Application/requirements-dev.txt
export DJANGO_DEBUG=1
.venv/bin/python 03_Application/src/manage.py migrate
.venv/bin/python 03_Application/src/manage.py seed_demo
.venv/bin/python 03_Application/src/manage.py createsuperuser
.venv/bin/python 03_Application/src/manage.py runserver 127.0.0.1:8000
```

Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r 03_Application/requirements.txt -r 03_Application/requirements-dev.txt
$env:DJANGO_DEBUG = '1'
.\.venv\Scripts\python.exe 03_Application/src/manage.py migrate
.\.venv\Scripts\python.exe 03_Application/src/manage.py seed_demo
.\.venv\Scripts\python.exe 03_Application/src/manage.py createsuperuser
.\.venv\Scripts\python.exe 03_Application/src/manage.py runserver
```

[Giriş](http://127.0.0.1:8000/giris/), [öğrenci kaydı](http://127.0.0.1:8000/kayit/) ve [yönetim](http://127.0.0.1:8000/yonetim/). İlk yöneticiyi kendi yerel kurulumunuzda oluşturun; depoda ortak yönetici parolası yoktur. `seed_demo` yalnızca sentetik fakülteler, odalar ve parolası kullanılamaz bir örnek akademisyen ekler. Giriş yapılabilen akademisyen hesabını yönetimde **Hesaplar → Ekle** ile oluşturun. Öğrenci kendi kayıt ekranını kullanır.

Varsayılan okul uzantısı mevcut kurulumdaki `isparta.edu.tr` olarak korunur. İşveren taslağındaki örnek için `STUDENT_EMAIL_DOMAIN=ogr.universite.edu.tr` ayarlanabilir. Gerçek uzantı işveren tarafından kesinleştirilmelidir. [Örnek ortam dosyası](03_Application/.env.example) otomatik yüklenmez; değişkenler işletim sisteminde tanımlanır.

SQLite verisi varsayılan olarak `03_Application/src/local.sqlite3` dosyasında tutulur; `SQLITE_PATH` ile ayrı dosya seçilebilir. PostgreSQL için `POSTGRES_DB`, `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_HOST` ve `POSTGRES_PORT` değişkenlerini tanımlayıp `migrate` çalıştırın. Satır kilitleri ve yük doğrulaması PostgreSQL üzerinde yapılır. Gerçek veriye geçiş öncesi yedek alın; yeni kısıtlar hatalı eski kayıtlarda geçişi durdurur ve bu kayıtları silmez.

`DJANGO_DEBUG=1` yalnızca yerel geliştirme içindir. HTTPS kurulumunda `DJANGO_DEBUG=0`, rastgele `DJANGO_SECRET_KEY`, uygun `DJANGO_ALLOWED_HOSTS` ve `DJANGO_HTTPS=1` tanımlanır. Üretim dağıtımı bu çalışma kapsamında yapılmadı.

## Tekrar doğrulama

```bash
export DJANGO_DEBUG=1
.venv/bin/python 03_Application/src/manage.py test apps.accounts apps.rooms apps.appointments --verbosity 2
.venv/bin/python -m ruff check 03_Application/src --select E4,E7,E9,F
.venv/bin/python 03_Application/src/manage.py makemigrations --check --dry-run
```

Aynı testler PostgreSQL bağlantı değişkenleriyle çalıştırıldığında 10 yarış testi de yürütülür. Django yalnızca `test_` önekli geçici test veritabanını oluşturup kaldırır; geliştirme verisi değişmez.

Tarayıcılar:

```bash
.venv/bin/python -m playwright install chromium firefox
PLAYWRIGHT_BROWSER=chromium .venv/bin/python 03_Application/src/manage.py test apps.appointments.browser_tests --verbosity 2
PLAYWRIGHT_BROWSER=firefox .venv/bin/python 03_Application/src/manage.py test apps.appointments.browser_tests --verbosity 2
.venv/bin/python 03_Application/tests/verification/persistence.py
```

Bu oturumun tarayıcıları `/private/tmp/faculty-audit/browsers` dizinine indirildi. Hazır ortamda `PLAYWRIGHT_BROWSERS_PATH=/private/tmp/faculty-audit/browsers` ve `.venv314/bin/python` kullanın. Genel kurulum komutları varsayılan tarayıcı önbelleğini kullanır. `TEST_EVIDENCE_PATH` isteğe bağlı JSON sonuç yolunu, `BROWSER_EVIDENCE_DIR` ekran görüntüsü dizinini belirler. PowerShell'de ortam değişkenlerini `$env:AD = 'değer'` biçiminde atayın.

Kapsam:

```bash
cd 03_Application/src
../../.venv/bin/python -m coverage run --rcfile=../.coveragerc manage.py test apps.accounts apps.rooms apps.appointments
../../.venv/bin/python -m coverage json --rcfile=../.coveragerc -o coverage.json
../../.venv/bin/python ../tests/verification/check_coverage.py coverage.json
```

Yük testi için ayrıca `requirements-performance.txt` yükleyin ve **boş, ayrı, adı `faculty_perf_` ile başlayan** PostgreSQL veritabanını bağlantı değişkenlerinde seçin. Ardından kökten:

```bash
.venv/bin/python -m pip install -r 03_Application/requirements-performance.txt
.venv/bin/python 03_Application/tests/performance/run_local.py
```

Araç 30 oda ve 1.000 geçmiş rezervasyon ekler; 20 sentetik kullanıcıyla 310 saniyelik ölçüm yapar, yerel test sunucusunu sonlandırır. Boş olmayan veya uygun önekli olmayan veritabanına yazmayı reddeder. Kanıtları yeniden çalıştırmadan önce arşivleyin; varsayılan çıktı `05_Dynamic_Testing/Evidence/Improvement/Performance/` dizinidir. Hazır kullanıcılar sonrası en az 300 saniye ve p95 ≤ 2000 ms otomatik denetlenir. Bu oturumdaki eksik süreli ilk koşu `Performance-Incomplete/` altında korunmuştur.

## Gereksinim sürümü ve açık kararlar

Onaylı SRS v1.0 bulunamadı; [özgün DOCX](Fakülte%20Çalışma%20Odası%20ve%20Akademisyen%20Randevu%20Sistem%20Gereksinimleri.docx) ve [SRS v0.1](01_Requirements/SRS_v0.1.pdf) esas alındı. Eski gereksinim dosyaları değiştirilmedi. [Belirsizlik analizi](REQUIREMENTS_GAP_ANALYSIS.md) ve [teknik inceleme](04_Static_Verification/Improvement_Review.pdf) işveren onayı bekleyen kararları içerir.

Mevcut davranışlar: başlamış ama bitmemiş oda rezervasyonu iki aktif rezervasyon kotasına dahildir; oda kapatılırken yalnızca gelecekte başlayacak aktif rezervasyonlar iptal edilir. Randevulu dilimi kaldıran blok düzenlemesi reddedilir; başlamış blok değiştirilemez. Gelecekteki blok kaldırıldığında bekleyen/onaylı randevular iptal edilir. Geçmiş rezervasyonlu oda arşivlenir. Pasif hesapların kayıtları korunur, yeni işlem ve mevcut oturum erişimi engellenir. Başlangıç/bitiş sınırlarında sunucunun Türkiye saati kullanılır. Durumlar listeler okunurken ve ilgili servislerde ihtiyaç oldukça senkronize edilir; arka plan zamanlayıcı çalıştırıldığı iddia edilmez.

NFR-04/BG-02 için [beş katılımcılı plan ve boş kayıt formu](06_Validation/Usability_Test_Plan.pdf) hazırdır. Bağımsız UAT, işveren onayı, karşılıklı insan PR incelemeleri ve bireysel katkı beyanları bekler. [Ekip görev dağılımı](TEAM_TASK_DISTRIBUTION.md) korunmuştur; AI katkısı [AI_USAGE_LOG.md](AI_USAGE_LOG.md) içinde açıklanır.

## Teslim ve geçmiş

Önceki raporların ve XLSX tabloların özgün kopyaları ilgili klasörün `Archive/v1.1/` dizinindedir. Güncel teslim kararı [V&V özeti](08_Final_Assessment/VV_Summary_Report.pdf), [kalite metrikleri](08_Final_Assessment/Quality_Metrics_Report.pdf) ve [teslim kontrol listesi](DELIVERABLE_CHECKLIST.md) üzerinden değerlendirilmelidir. Kök analiz/yol haritasının tarihli bölümleri geçmiş kayıttır.

- [Proje deposu](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi)
- [v1.0 teknik başlangıç etiketi](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/tree/v1.0) (`61ced3e`)
- [v1.1 önceki teknik teslim etiketi](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/tree/v1.1) (`5927b26`)
- [Önceki başarılı CI](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/actions/runs/48522682304), [önceki BUG-01 başarısız CI](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/actions/runs/48520947773), [önceki yük koşusu](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/actions/runs/48521504872)

Bu bağlantılar önceki teslim kayıtlarından korunmuştur; bu oturumda uzak çalıştırmalar yeniden sorgulanmadı. Yeni CI yapılandırması hesap, eş zamanlılık, kapsam ve iki tarayıcı işlerini içerir; branch push edilmediği için uzakta çalışmadı. Eski commitler ve etiketler değiştirilmedi; push/merge kullanıcı incelemesine bırakılmıştır. Teknik v1.1 etiketi, bağımsız kabulün tamamlandığını kanıtlamaz.

Django BSD-3-Clause, Psycopg LGPL-3.0, Playwright ve Locust Apache-2.0, Requests Apache-2.0, Ruff MIT, Radon MIT, Bandit Apache-2.0, Coverage.py Apache-2.0 lisanslıdır. Kullanılan gerçek paket sürümleri [ortam kaydındadır](05_Dynamic_Testing/Evidence/Improvement/environment.txt). Mevcut kütüphane görseli önceki ImageGen çalışmasından korunmuştur.
