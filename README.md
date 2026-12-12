# Fakülte Çalışma Odası ve Akademisyen Randevu Sistemi

> **12 Aralık 2026 teslim güncellemesi.** Beş ilk kullanıcı, üç görevin her birini yardım almadan ve 180 saniye içinde tamamladı. [Katılımcı sonuçları](06_Validation/DEGERLENDIRME_KAYDI.md#nfr-04-kullanılabilirlik-ölçümü) ve [final teslim takibi](FINAL_TESLIM_TAKIP.md) günceldir. Bağımsız UAT ile işveren onayları bekleniyor. Tarihsel `v1.1` etiketi ve güncel kanıt paketi SHA’sı teslim manifestinde ayrı belirtilir. Aşağıdaki durum bölümleri tarihlidir.

> Güncel main: `bf34186`; PR #5 birleştirildi, PR #2/#4 kapalı. Main CI #32 başarılı. Uygulama/test ağacı korunur; bağımsız UAT sonuçları bekleniyor. Güncel kayıt FINAL_AUDIT_REPORT.md başındadır; önceki açık PR ifadeleri tarihsel kayıttır.

## Nihai teslim adayı — 12.12.2026

[Final PR #5](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/pull/5) açık; `5444942` için push #26 ve PR #27 CI başarılı. UAT ZIP temiz geçici dizinde kuruldu ve üç rol girişi doğrulandı. Main’e merge yapılmadı. Son commit/CI paket manifestinde.

Son doğrulama: PostgreSQL **194 Pass / 3 Skip**, SQLite **181 Pass / 16 Skip**; Chrome ve Firefox **20’şer Pass**. Test seviyesi: **18 Unit, 176 Integration, 20 farklı System**. Fail yok. Satır kapsamı **%95,20**, dal **%84,07**; satır değeri ayrı deyim ölçümü değildir. 30 oda/1000 başlangıç rezervasyonu/20 kullanıcı yükü **309,6 sn**, **10.711 istek, 0 hata, p95 200 ms**.

[Final denetim](FINAL_AUDIT_REPORT.md), [teslim takibi](FINAL_TESLIM_TAKIP.md), [bağımsız UAT kurulumu ve beş senaryo](06_Validation/UAT_PAKETI.md), [NFR-04 raporu](06_Validation/NFR04_Kullanilabilirlik_Raporu.md), [işveren onay formu](01_Requirements/ISVEREN_ONAY_FORMU.md), [güncel kapsam HTML](05_Dynamic_Testing/Coverage_Report/final-html/index.html).

Bildirilen beş katılımcının süreleri her görevde ≤180 sn; ilk kullanım/yardımsızlık/tarih/sürüm/geri bildirim teyidi bekler. Bağımsız UAT **5 Not Run**; işveren onaylı SRS v1.0 ve CR-03 kanıtı, gerçek SMTP teslimi eksiktir. **Teknik aday hazır; nihai akademik kabul tamamlanmış değildir.** Eski rapor bölümleri tarihli geçmiş kayıtlardır. Güncel PDF’lerin ilk bölümü final ölçümlerini, işaretli ekleri eski sürümü gösterir.

Temiz kurulum ve demo için `DEMO_DATA.md` ve UAT paketini izleyin. Kendi parolanızı ortamda tanımlayın; pakette hazır parola yoktur. Giriş: `http://127.0.0.1:8000/giris/`. Öğrenci `elif@students.example.test`, akademisyen `deniz@example.test`, yönetici `ece@example.test` kurgusal hesaplardır. Gerçek SMTP sağlanmadığında posta kutusu simülasyonu gerçek teslim sayılmaz.


Django tabanlı Türkçe web uygulaması. Öğrenciler oda rezervasyonu ve akademisyen randevusu oluşturur; akademisyenler ofis saatlerini ve talepleri yönetir; yöneticiler fakülteleri, odaları, hesapları ve rezervasyonları yönetir. Mevcut Django Templates, Django Admin ve SQLite/PostgreSQL mimarisi korunmuştur.

## Güncel Aşama 3 — CR-03 ve ISUBÜ arayüzü

Uygulama kodu `815e6a2` / `4267033` / `ba842ed` / `2f78360`; çalışma dalı `dilara/proje-iyilestirme`. Yerel yedek `backup/asama3-oncesi-20261210` → `7744b76`. Main, eski commitler ve etiketler korunur; push/merge yapılmadı.

Öğrenci e-posta doğrulaması bu talepte bildirilen işveren onayıyla **CR-03** olarak eklendi; gerçek imza/mesaj kanıtı bekler. Kayıt doğrulanmamış hesap oluşturur; öğrenci işlemlerine erişim için tek kullanımlık bağlantıyla onay gerekir. Şifre sıfırlama ve genel bildirimler hâlâ kapsam dışıdır. Eski e-posta bayrakları kanıt sayılmaz; `0007` öğrencileri doğrulama bekliyor durumuna geçirir, hesap/şifre/ilişkileri korur. Gerçek veriye migration öncesinde veri yedeği ve `migrate --plan` gerekir; bu oturumda yalnız izole/sentetik veriye yazıldı.

- PostgreSQL: **183 senaryo, 180 Pass / 3 kapsam Skip**, SQLite: **167 Pass / 16 Skip** (13 PostgreSQL yarışı ve aynı 3 kapsam senaryosu).
- Chrome ve Firefox: **18'er Pass**; 1366×768, 1920×1080, 768×768, 390×768. Gerçek üç rol ve doğrulama bekleyen demo akışı ayrıca kontrol edildi.
- Coverage.py: **1025/1081 yürütülebilir satır (%94,82)**; **203/244 dal (%83,20)**. Bu satır ölçümü ayrı AST statement sayımı değildir. Mevcut %80 satır/%70 dal CI kapıları korundu. Ruff/üretim Bandit: 0 bulgu.
- NFR-01: **30 oda, 1000 başlangıç rezervasyonu, 20 kullanıcı, 309,65 saniye, 10268 istek/0 hata**. Takvim p95 **120 ms**, oluşturma p95 **350 ms**, toplam p95 **290 ms**.
- Gerçek veriye dayalı öğrenci özeti, oda/tarih/saat/kapasite/müsaitlik araması ve alternatifler; akademisyen araması/en yakın slot; durum/dönem filtreleri, akademisyen ajandası ve yönetim sayaçları. Mevcut kota/doluluk/iptal/transaction kuralları korunur.

[UI/UX raporu](UI_UX_IMPROVEMENT_REPORT.md), [doğrulama mimarisi ve demo](EMAIL_VERIFICATION_REPORT.md), [insan görevleri](KALAN_INSAN_GOREVLERI.md), [RTM](02_Test_Planning/Stage3_Traceability.json), [CR](07_Defect_Management/CR-03_EMAIL_VERIFICATION.md) ve [ham kanıtlar](05_Dynamic_Testing/Evidence/Stage3/). Güncel PDF ekleri `01_Requirements/SRS_CR03_Revision.pdf`, `07_Defect_Management/Change_Request_CR03.pdf`, `08_Final_Assessment/Stage3_Verification_Report.pdf` içindedir. XLSX'lerde yeni **Aşama 3 CR03** sayfası vardır; önceki dosyalar `Archive/pre-Stage3-7744b76/` içinde birebir korunur. Diğer PDF'ler önceki revizyonların tarihli kayıtlarıdır.

### Hazır yerel demo

`http://127.0.0.1:8000/giris/` açıktır. Ayrı SQLite: `/private/tmp/faculty-stage3-demo.sqlite3`. Sentetik adresler: `student@students.example.test`, `academic@demo.example.test`, `admin@demo.example.test`; doğrulama denemesi için `pending@students.example.test`. Parola kaynak kodunda/raporda yoktur; kullanıcıya oturum sonunda bildirilir ve yalnız özel yerel `/private/tmp/faculty-audit/stage3-demo-credentials.json` dosyasında tutulur. Bunlar gerçek üniversite hesapları değildir. Önceden doğrulanmış sentetik öğrenci yalnız demo/test fixture'ıdır; üretim için doğrulama atlatma anahtarı yoktur.

Sunucu durdurulursa kökten:

```bash
DJANGO_DEBUG=1 STUDENT_EMAIL_DOMAIN=students.example.test SQLITE_PATH=/private/tmp/faculty-stage3-demo.sqlite3 EMAIL_FILE_PATH=/private/tmp/faculty-stage3-mail .venv314/bin/python 03_Application/src/manage.py runserver 127.0.0.1:8000 --noreload
```

Doğrulamayı gösterme:

1. Bekleyen sentetik hesapla giriş yapın veya `students.example.test` uzantısıyla yeni sentetik kayıt oluşturun.
2. Bekleme ekranında spam/süre açıklamasını görün. Mevcut oturum kendi adresi için yeniden gönderebilir; 60 saniye dolmadan sunucu ve arayüz engeller.
3. Özel yerel posta dizinindeki son mesajı editörde açın; bağlantıda kayıt parolasından farklı yeni bir parola belirleyip onaylayın. GET tek başına doğrulamaz; eski parola geçersiz olur.
4. Giriş yapıp rezervasyon deneyin. Bağlantıyı yeniden açtığınızda ikinci tüketim kabul edilmez.

Bu **yerel posta simülasyonudur**, gerçek teslim değildir. Özel posta dizini 0700, dosyaları 0600; tokenleri ekran görüntüsüne/Git'e kopyalamayın. Üretimde yerel backend kapalıdır; HTTPS ve gerçek SMTP gerekir. SMTP ayarları ve durum modeli [e-posta raporunda](EMAIL_VERIFICATION_REPORT.md), değişkenler `.env.example` içindedir; ortam dosyası otomatik yüklenmez. SMTP sağlanmadı; bu insan yapılandırma görevidir.

## Önceki kontrollü entegrasyon — tarihli kayıt

`dilara/proje-iyilestirme` üzerinde Zeynep'in `987ea96` commitinden uygun arayüz ve Hesabım geliştirmeleri seçilerek alındı. Uygulama kodu `c961602`; önceki dört Dilara commiti, servis güvenliği, veritabanı kısıtları ve CI korundu. Kaynak dalın tamamı Git merge ile alınmadı.

- PostgreSQL: **158 senaryo, 155 Pass / 3 kapsam Skip / 0 Fail**. SQLite: **144 Pass / 14 Skip** (11 PostgreSQL yarışı ve aynı 3 kapsam senaryosu).
- Chrome ve Firefox: **17'şer Pass**, üç rol, E-01–E-07 ve Hesabım; 1366×768 / 390×768.
- Kapsam: **808/839 satır (%96,31)**, **140/160 dal (%87,50)**. Ruff ve üretim Bandit bulgusu yok. Temiz kurulum ve ortak/Dilara/Zeynep şemalarından veri koruyan geçiş testleri geçti.
- NFR-01: 30 oda / 1.000 başlangıç rezervasyonu / 20 kullanıcı, hazır kullanıcılar sonrası **309,81 saniye**, **9.963 istek / 0 hata**; takvim p95 **190 ms**, rezervasyon p95 **560 ms**, toplam p95 **470 ms**.
- Hesabım: yalnızca kendi ad/soyadı ve mevcut şifreyle parola değiştirme. Mevcut oturum korunur, diğer oturumlar geçersizleşir. Girişte rol seçimi yetki vermez.
- E-posta doğrulama, şifre sıfırlama ve panelden tam yetkili yönetici oluşturma etkin değil. Üç Skip bu kapsam kararlarını açıkça kaydeder; başarı sayılmaz. NFR-04 ve bağımsız insan kabulü bekler.

[26 dosyanın incelemesi ve migration kararları](08_Final_Assessment/INTEGRATION_REVIEW.md), [gerçek sonuç raporu](05_Dynamic_Testing/INTEGRATION_TEST_REPORT.md), [güncel RTM eki](02_Test_Planning/Integration_Traceability.json), [ham kanıtlar](05_Dynamic_Testing/Evidence/Integration/) ve [kapsam HTML](05_Dynamic_Testing/Coverage_Report/integration-html/index.html).

Yerel yedek: `backup/dilara-proje-iyilestirme-pre-entegrasyon-20261210-e1f79a5`. Main ve uzak dallar değiştirilmedi; push yapılmadı. Mevcut veritabanına geçmeden önce ayrı veri yedeği alın ve `migrate --plan` inceleyin. Yeni Accounts merge migration'ı iki geçmişi bağlar; kullanılmayan `email_verified` sütunu yalnızca tarihsel veriyi korur, doğrulama akışı sağlamaz. Hatalı eski verilerde kısıt hatası otomatik kayıt silerek aşılmaz.

## Önceki iyileştirme doğrulaması — tarihli kayıt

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
# Çeşitli demo hesapları için DEMO_DATA.md: ayrı campus-demo veritabanı ve kendi parola ortam değişkeniniz gerekir.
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

Aynı testler PostgreSQL bağlantı değişkenleriyle çalıştırıldığında 11 yarış testi de yürütülür. Üç kapsam dışı senaryo gerekçeleriyle Skip kalır. Django yalnızca `test_` önekli geçici test veritabanını oluşturup kaldırır; geliştirme verisi değişmez.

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
PERFORMANCE_EVIDENCE_DIR="$PWD/05_Dynamic_Testing/Evidence/Integration/Performance-New" .venv/bin/python 03_Application/tests/performance/run_local.py
```

Araç 30 oda ve 1.000 geçmiş rezervasyon ekler; 20 sentetik kullanıcıyla 310 saniyelik ölçüm yapar, yerel test sunucusunu sonlandırır. Boş olmayan veya uygun önekli olmayan veritabanına yazmayı reddeder. Araç dolu kanıt dizinine yazmayı reddeder. Her yeni koşuda boş bir `PERFORMANCE_EVIDENCE_DIR` seçin; varsayılan çıktı `05_Dynamic_Testing/Evidence/Improvement/Performance/` dizinidir. Hazır kullanıcılar sonrası en az 300 saniye ve p95 ≤ 2000 ms otomatik denetlenir. Bu oturumdaki eksik süreli ilk koşu `Performance-Incomplete/` altında korunmuştur.

## Gereksinim sürümü ve açık kararlar

Onaylı SRS v1.0 bulunamadı; [özgün DOCX](Fakülte%20Çalışma%20Odası%20ve%20Akademisyen%20Randevu%20Sistem%20Gereksinimleri.docx) ve [SRS v0.1](01_Requirements/SRS_v0.1.pdf) esas alındı. Eski gereksinim dosyaları değiştirilmedi. [Belirsizlik analizi](REQUIREMENTS_GAP_ANALYSIS.md) ve [teknik inceleme](04_Static_Verification/Improvement_Review.pdf) işveren onayı bekleyen kararları içerir.

Mevcut davranışlar: iki rezervasyonluk kota yalnızca henüz başlamamış Aktif kayıtları sayar (`starts_at > now`); başlamış ama bitmemiş kayıt kotadan çıkar, bitene kadar odayı dolu tutar ve arşivlemeyi engeller; oda kapatılırken yalnızca gelecekte başlayacak aktif rezervasyonlar iptal edilir. Randevulu dilimi kaldıran blok düzenlemesi reddedilir; başlamış blok değiştirilemez. Gelecekteki blok kaldırıldığında bekleyen/onaylı randevular iptal edilir. Geçmiş rezervasyonlu oda arşivlenir. Pasif hesapların kayıtları korunur, yeni işlem ve mevcut oturum erişimi engellenir. Başlangıç/bitiş sınırlarında sunucunun Türkiye saati kullanılır. Durumlar listeler okunurken ve ilgili servislerde ihtiyaç oldukça senkronize edilir; arka plan zamanlayıcı çalıştırıldığı iddia edilmez.

NFR-04/BG-02 için [beş katılımcılı plan ve boş kayıt formu](06_Validation/Usability_Test_Plan.pdf) hazırdır. Bağımsız UAT, işveren onayı, karşılıklı insan PR incelemeleri ve bireysel katkı beyanları bekler. [Ekip görev dağılımı](TEAM_TASK_DISTRIBUTION.md) korunmuştur; AI katkısı [AI_USAGE_LOG.md](AI_USAGE_LOG.md) içinde açıklanır.

## Teslim ve geçmiş

Önceki raporların ve XLSX tabloların özgün kopyaları ilgili klasörün `Archive/v1.1/` dizinindedir. Bu entegrasyonun güncel teknik kararı yukarıdaki inceleme/test/RTM eklerindedir. Aşağıdaki PDF/XLSX dosyaları önceki revizyonun tarihli kanıtlarıdır ve korunmuştur. Önceki teslim kararı [V&V özeti](08_Final_Assessment/VV_Summary_Report.pdf), [kalite metrikleri](08_Final_Assessment/Quality_Metrics_Report.pdf) ve [teslim kontrol listesi](DELIVERABLE_CHECKLIST.md) üzerinden değerlendirilmelidir. Kök analiz/yol haritasının tarihli bölümleri geçmiş kayıttır.

- [Proje deposu](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi)
- [v1.0 teknik başlangıç etiketi](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/tree/v1.0) (`61ced3e`)
- [v1.1 önceki teknik teslim etiketi](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/tree/v1.1) (`5927b26`)
- [Önceki başarılı CI](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/actions/runs/48522682304), [önceki BUG-01 başarısız CI](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/actions/runs/48520947773), [önceki yük koşusu](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/actions/runs/48521504872)

Bu bağlantılar önceki teslim kayıtlarından korunmuştur; bu oturumda uzak çalıştırmalar yeniden sorgulanmadı. Yeni CI yapılandırması hesap, eş zamanlılık, kapsam ve iki tarayıcı işlerini içerir; branch push edilmediği için uzakta çalışmadı. Eski commitler ve etiketler değiştirilmedi; push/merge kullanıcı incelemesine bırakılmıştır. Teknik v1.1 etiketi, bağımsız kabulün tamamlandığını kanıtlamaz.

Django BSD-3-Clause, Psycopg LGPL-3.0, Playwright ve Locust Apache-2.0, Requests Apache-2.0, Ruff MIT, Radon MIT, Bandit Apache-2.0, Coverage.py Apache-2.0 lisanslıdır. Kullanılan gerçek paket sürümleri [ortam kaydındadır](05_Dynamic_Testing/Evidence/Improvement/environment.txt). Mevcut kütüphane görseli önceki ImageGen çalışmasından korunmuştur.

### Aşama 3.1 arayüz revizyonu

Üç rol ortak açık tasarım sistemini kullanır. Ekran bazlı önce/sonra görüntüleri, tarayıcı kapsamı, gerçek test sonuçları ve yerel inceleme komutu [UI_VISUAL_REVIEW.md](UI_VISUAL_REVIEW.md) içindedir. Kullanıcının manuel tasarım kabulü beklenmektedir; push/merge yapılmamıştır.

Aşama 3.2 sunum kurulumu: [DEMO_DATA.md](DEMO_DATA.md). `seed_demo` artık yalnız ayrı `campus-demo-*.sqlite3` dosyası ve yerel parola ortam değişkeniyle çalışır; normal veritabanında kullanılmaz.

## SMTP ve son teknik doğrulama - 12.12.2026

Mevcut Django SMTP backend’i kullanılır; yeni posta servisi bağımlılığı yoktur. Yerel dosya kutusu gerçek teslim değildir. SMTP sunucusunun mesajı kabul etmesi de alıcı kutusuna teslim kanıtı değildir.

Seçenekler: Brevo ücretsiz planı günlük 300 gönderim sunar; SMTP hesabı, gönderen doğrulaması ve transactional etkinleştirme gerekir. Mevcut Gmail hesabı 2 adımlı doğrulama ve uygun hesaplarda uygulama parolasıyla düşük hacimli sunum için alternatif olabilir. Kurumsal politikalar engelleyebilir. Yeni hesap açılmadı, hizmet satın alınmadı. Kaynaklar: https://help.brevo.com/hc/en-us/articles/208580669 ; https://help.brevo.com/hc/en-us/articles/7924908994450 ; https://support.google.com/mail/answer/7104828

Yerelde, sırları terminal çıktısına veya bu belgeye yazmadan ortamı ayarlayın:

```sh
export EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
export EMAIL_HOST=smtp-relay.brevo.com
export EMAIL_PORT=587
export EMAIL_USE_TLS=1
export EMAIL_USE_SSL=0
# EMAIL_HOST_USER: sağlayıcının SMTP login değeri
# EMAIL_HOST_PASSWORD: SMTP anahtarı / uygulama parolası (normal hesap parolası değil)
# DEFAULT_FROM_EMAIL: sağlayıcıda doğruladığınız gönderen
# PUBLIC_APP_URL: alıcının erişebildiği uygulama kökü
```

Bu değişkenlere gerçek değerleri sadece yerel oturumunuzda girin. Django .env dosyasını otomatik yüklemez. 465 kullanırsanız EMAIL_USE_SSL=1, EMAIL_USE_TLS=0 seçin. Üretimde HTTPS, DEBUG=0, gizli SECRET_KEY ve DJANGO_HTTPS=1 gerekir. 127.0.0.1 bağlantısı başka kişinin bilgisayarında sizin uygulamanıza ulaşmaz; yerel ölçüm aynı bilgisayarda yapılabilir.

Gerçek teslim kontrolü: size ait alıcı adresiyle normal öğrenci kayıt formunu kullanın; gerekiyorsa STUDENT_EMAIL_DOMAIN ayarını kendi test adresinizin alanına yalnız ayrı demo ortamında ayarlayın. Alıcı kutusundan iletiyi açın, yeni parola ile doğrulayın, giriş yapın. Yeniden kullanım/geçersiz/süresi dolmuş bağlantı ve 60 saniye yeniden gönderme sınırını kontrol edin. Kayıt tarihi/SHA, sağlayıcı, teslim gecikmesi ve token/adres gizlenmiş gözlem kanıtını kaydedin. Parola veya bağlantı tokenini rapora koymayın. Gerçek kutu kontrolünü kullanıcı yapmalıdır; şu an sonuç Not Run.

Otomatik Django testleri locmem backend veya mock SMTP kullanır; gerçek alıcılara e-posta göndermez. Üretim anahtarlarını CI’a eklemeyin. Gönderim başarısızsa mevcut Türkçe hata/yeni deneme mesajı korunur; rol/kilit/token süreleri değiştirilmez.

## Gmail ile özel yerel doğrulama denemesi

Proje kökündeki `.env` Git dışında tutulur ve POSIX izinleri 0600’dır. Gmail için `smtp.gmail.com`, 587, `EMAIL_USE_TLS=1`, `EMAIL_USE_SSL=0` hazırdır. Yerelde doldurulacaklar: `EMAIL_HOST_USER` (proje Gmail), `EMAIL_HOST_PASSWORD` (16 karakter uygulama parolası, boşluksuz), `DEFAULT_FROM_EMAIL` (aynı Gmail), `SMTP_TEST_RECIPIENT` (kontrol edilen alıcı Gmail). Bu bilgileri mesaja veya rapora yazmayın.

Açık yerel başlatıcı `.env` dosyasını kabuk çalıştırmadan okur; üretim ve CI `src/manage.py` kullanmaya devam eder. Yerel dosya, başka ortamdan gelen PostgreSQL ayarlarını kaldırıp ayrı `/private/tmp/campus-gmail-verification.sqlite3` dosyasını kullanır; gerçek DB’ye dokunmaz. Gmail alan adı yalnız bu izole SMTP denemesi içindir; üretim öğrenci alan adı değişmez.

```sh
.venv314/bin/python 03_Application/run_local.py check
.venv314/bin/python 03_Application/run_local.py migrate
.venv314/bin/python 03_Application/run_local.py runserver 127.0.0.1:8003 --noreload
```

`.env` değiştiğinde yerel sunucuyu yeniden başlatın. Alıcı aynı bilgisayarda `http://127.0.0.1:8003` adresinden doğrulamayı tamamlayabilir. Posta kutusuna ulaştığını kullanıcı teyit etmeden teslim Pass yazılmaz. Bu aşamada gerçek mesaj henüz gönderilmedi. Özel ayar okuyucusunun dört testi geçti; bunlar mevcut 200 uygulama testine eklenmez.

### Gerçek Gmail sonucu

CR03-SMTP-REAL-01, 5e9286e: Kullanıcı gerçek kutuya teslimi, bağlantıyla doğrulamayı ve öğrenci girişini teyit etti. Pass. Adres ve sırlar kaydedilmedi; bağımsız UAT veya işveren onayı değildir. Eski hazırlık bölümlerindeki henüz gönderilmedi/teyit bekleniyor ifadeleri tarihsel kayıttır.
