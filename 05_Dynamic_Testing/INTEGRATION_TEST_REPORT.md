# Kontrollü entegrasyon test ve regresyon raporu

10 Aralık 2026; uygulama commit'i `c961602`, başlangıç `e1f79a5`, kaynak Zeynep commit'i `987ea96`. Python 3.14.0 / Django 5.2.20 / PostgreSQL 18.6; Türkiye saati. Çalıştırmalar yereldir. Gerçek veri, üretim veritabanı, SMTP veya ücretli hizmet kullanılmadı. Uzak CI sonucu üretilmedi.

## Gerçek yürütme sonuçları

- Başlangıç SQLite: 127 senaryo, **117 Pass / 10 PostgreSQL Skip**. [Metin](Evidence/Integration/baseline-sqlite.txt), [JSON](Evidence/Integration/baseline-sqlite.json).
- Son PostgreSQL regresyonu: 158 senaryo, **155 Pass / 3 kapsam Skip / 0 Fail / 0 Error**, 84,382 saniye. [Metin](Evidence/Integration/postgresql-reviewed.txt), [JSON](Evidence/Integration/postgresql-reviewed.json).
- SQLite tam koşu: 158 senaryo, **144 Pass / 14 Skip / 0 Fail / 0 Error**, 46,310 saniye. Atlamalar 11 PostgreSQL yarışı ve 3 kapsam senaryosudur. [Metin](Evidence/Integration/sqlite-final.txt), [JSON](Evidence/Integration/sqlite-final.json). Son menü rolü ve kapatma önizleme test ekleri ayrıca [hesap/yönetim tekrar koşusunda](Evidence/Integration/account-reviewed-sqlite.json) geçti.
- Son Chromium 159.0.8154.6: **17/17 Pass**, 77,577 saniye. [Metin](Evidence/Integration/browser-chrome-reviewed.txt), [JSON](Evidence/Integration/browser-chrome-reviewed.json).
- Son Firefox 159.0: **17/17 Pass**, 86,022 saniye. [Metin](Evidence/Integration/browser-firefox-reviewed.txt), [JSON](Evidence/Integration/browser-firefox-reviewed.json).
- Coverage.py: **808/839 yürütülebilir satır (%96,31)**, **140/160 dal (%87,50)**; mevcut %80/%70 eşikleri geçti. [JSON](Coverage_Report/integration.json), [HTML](Coverage_Report/integration-html/index.html), [eşik çıktısı](Evidence/Integration/coverage-check.txt). Ölçüm `apps` Python üretim kodudur; migration, test ve demo seed dışarıdadır. HTML/CSS/JS ve Django/config kodu bu yüzdeye dahil değildir.
- Ruff E4/E7/E9/F: **0 bulgu**, [JSON](Evidence/Integration/ruff.json). Üretim uygulama kodunda Bandit: **0 bulgu**, [JSON](Evidence/Integration/bandit-production-integration.json). Bu araçlar kapsamlı güvenlik sertifikası değildir.
- `makemigrations --check --dry-run`: **No changes detected**; [çıktı](Evidence/Integration/migrations-check.txt). Temiz DB bütün migration'ları uyguladı; geçmiş şemalardan geçiş testleri hem PostgreSQL hem SQLite'de geçti.
- NFR-05: iki gerçek sunucu süreci arasında rezervasyon, durum ve oturum korundu; HTTP **200/200**. [Çıktı](Evidence/Integration/persistence.txt).
- Entegre uygulama ayrı sentetik SQLite dosyasıyla `127.0.0.1:8000` üzerinde başlatıldı; giriş **HTTP 200**. [Kurulum](Evidence/Integration/local-start.txt), [HTTP](Evidence/Integration/local-http.txt). Önceki yerel veritabanı değiştirilmedi.

Süreler aynı makinede paralel doğrulama/yük çalışması sırasında ölçüldü; farklı koşular arasında performans karşılaştırması yapılmaz. İlk başarılı tarayıcı koşuları ve tüm ilk başarısız koşular da Integration dizininde tutuldu. Firefox test sunucusundaki Broken pipe mesajları sayfa geçişlerinde kesilen bağlantılardır; son test sonucu/istemci kontrollerinde hata yoktur.

## NFR-01 yeni yük ölçümü

Boş `faculty_perf_integration_20261210` veritabanında **30 oda, 1.000 başlangıç geçmiş rezervasyonu ve 20 sentetik öğrenci** hazırlandı. Locust 20 kullanıcıyla 310 saniye çalıştı; tüm kullanıcılar hazır olduktan sonraki süre **309,81 saniye**. **9.963 istek, 0 hata**; toplam p95 **470 ms**. Oda takvimi 3.310 istek / p95 **190 ms**; rezervasyon oluşturma 3.307 istek / p95 **560 ms**. Değerlendirme `passed=true`; en az 300 saniye/20 kullanıcı/p95 ≤ 2.000 ms koşulları sağlandı.

[Fixture sayıları](Evidence/Integration/Performance/data.txt), [özet](Evidence/Integration/Performance/summary.json), [Locust log](Evidence/Integration/Performance/locust.log), [CSV](Evidence/Integration/Performance/locust_stats.csv), [HTML](Evidence/Integration/Performance/locust.html). Bu yerel Django geliştirme sunucusu ölçümüdür; üretim kapasitesi garantisi değildir. Oluşturma/iptal çevrimi gerçek uygulama/CSRF/servis/veritabanı üzerinden yürüdü. Eski Improvement yük kanıtı değiştirilmedi. [Dolu kanıt dizini negatif kontrolü](Evidence/Integration/performance-preservation-guard.txt) beklenen exit 1 ile eski kanıta yazmadan durdu. Araç artık dolu kanıt dizinini reddeder; yeni koşuda boş `PERFORMANCE_EVIDENCE_DIR` gerekir.

## Entegrasyona özgü senaryolar

**INT-01 — Hesabım ve yetki:** üç rolün erişimi, anonim/pasif hesap engeli, yalnızca kendi ad/soyadı, başka kullanıcının kimliğiyle gönderim, sahte email/fakülte/rol/staff/superuser alanları, CSRF'siz POST, geçersiz işlem ve PUT; tüm beklenen engeller Pass. Girişte `rol=admin` seçmiş öğrenci öğrenci olarak kalır. Yanlışlıkla staff işareti olan öğrenciye yönetim bağlantısı/yönetici rolü gösterilmez. Testler `accounts.test_integration` ve kaynak `accounts.tests.ProfileTests` içindedir.

**INT-02 — Şifre:** yanlış mevcut parola, 7/8/20/21 karakter, harfsiz/rakamsız parola ve eşleşmeme; geçerli 8/20 kabul, diğerleri ret. Hash, mevcut oturumun sürmesi, başka oturumun geçersizleşmesi ve PostgreSQL'de aynı eski şifreyle iki eş zamanlı değişiklikten yalnızca birinin kabul edilmesi Pass. `accounts.test_profile_concurrency` yeni 11. yarış testidir.

**INT-03 — Yönetici sınırı:** FR-16 akademisyen oluşturma/fakülte zorunluluğu korundu. Öğrenci yönetim POST'u 403; süper kullanıcının bile `account_role=admin` ile panelden hesap yaratması reddedildi. Yetki devredilmiş yönetici rol/staff/superuser yükseltemedi. Oda kapatma önizlemesi gerçek iptal sayısını ve değişmemiş ilk durumu gösterdi; onay sonrası iptal ve yeniden açma regresyonu geçti.

**INT-04 — Kota/doluluk:** 10:00–12:00 kaydı 10:30'da kotadan çıkar, 11:00 dilimini dolu tutar. İki gelecek kayıt kabul edilir, üçüncüsü reddedilir. Başlangıçtan 1 mikrosaniye önce / tam başlangıç / 1 mikrosaniye sonra kota **2/1/1**; gerçek reserve çağrılarıyla engel/kabul yeniden doğrulandı. Bitişten hemen önce Aktif, bitişte Tamamlandı; oda doluluğu erken serbest bırakılmaz. Çakışan saat ve devam eden kayıtla arşivleme engeli Pass. `rooms.test_quota_integration` ve Zeynep'in `test_started_reservation_does_not_count_toward_future_quota` testi korundu.

**INT-05 — Veritabanı geçişi:** boş kurulum; ortak v1.1, Dilara ve Zeynep şemalarından ileri geçiş; kimlik/hash/kilit/sayaç/fakülte/oda/rezervasyon/slot/blok/randevu korunması; False `email_verified` metaverisinin değişmemesi; yinelenen eski e-postada geçişin kayıt silmeden durması Pass. Yalnızca Django geçici test DB'si geriye/ileriye taşındı; gerçek mevcut veritabanı test amacıyla değiştirilmedi. `accounts.test_migration_integration` dört senaryodur.

**INT-06 — Arayüz regresyonu:** üç rol, giriş/kayıt, oda listesi/takvim/özet/iptal, akademisyen listesi/müsaitlik/talep, rezervasyon/randevu geçmişi, ofis saati ekleme/düzenleme/panel, yönetici oda/rezervasyon/hesap listeleri ve Hesabım tarandı. 1366×768 ve 390×768'de taşma/etiket/kimlik kontrolleri, mobil menü, klavye odağı, iptalden vazgeçme, kapalı oda, kapasite ve canlı konu sayacı testleri geçti. [Görüntüler](Evidence/Integration/Screens-Reviewed/). Yönetim fakülte listesi/ekleme/düzenleme/korumalı silme, oda ekleme/düzenleme, akademisyen ekleme/düzenleme, grup listesi ve yerel parola formu da iki boyutta genişletilmiş testte geçti: [Chrome](Evidence/Integration/browser-chrome-admin-extended.json), [Firefox](Evidence/Integration/browser-firefox-admin-extended.json), [ek görüntüler](Evidence/Integration/Screens-Admin-Extended/). Bu ek koşu aynı test metodunun genişletilmiş halidir; bağımsız yeni test sayısı olarak eklenmez. Görüntüler AI tarafından örneklenerek incelendi; bağımsız insan kullanılabilirlik ölçümü yapılmadı.

**INT-07 — Kapsam dışı akış yokluğu:** posta servisi olmadan doğrudan öğrenci kaydı/giriş; `email_verified=False` kullanıcı girişi; reset/doğrulama adreslerinin 404 olması ve arayüz bağlantılarının yokluğu Pass. Şifre değiştirme oturum içi işlemdir; e-posta ile sıfırlama değildir.

Mevcut negatif/sınır testlerinin tamamı korundu: 0/1/3/4 saat, bugün+7/+8, oda kapasitesi, 59/60/61 dakika, 4/5/6 hatalı giriş, 9/10/200/201 konu karakteri, ofis bloğu sınırları, kayıt sahipliği, SQL/XSS girdileri, CSRF, pasif kullanıcı, durum geçişi ve süresi dolan randevu talepleri. Diğer on PostgreSQL yarışı oda/slot/kota, kapatma, randevu/onay/iptal ve blok değişikliklerini tekrar doğruladı.

## Atlananlar, başarısız ilk koşular ve izlenebilirlik

Üç gerekçeli Skip: `test_password_reset_requires_email_link_and_changes_password`, `test_inactive_account_password_reset_shows_same_message_without_email`, `test_superuser_can_create_another_administrator`. Kaynak testler korunur; ilgili özellikler kapsam dışında/işveren kararı beklediği için etkinleştirilmedi. Bunlar başarıya dönüştürülmedi. Öğrencinin yönetici oluşturamaması testi ayrı modülde mevcut daha güçlü 403 beklentisiyle çalışır. Kaynak 15 yeni testin 12'si (10 backend + 2 tarayıcı) çalışır, 3'ü açık Skip'tir.

İlk entegrasyon çalışmasında Django 5.2 şifre formu API uyarlaması hata verdi (`accounts-initial.txt`); `clean()` üzerinden doğrulama ile düzeltildi. İlk migration testi eski yaprak fixture'ını kurarken kardeş migration'ı fiziksel şemada bırakmıştı (`backend-sqlite.txt`); yalnızca geçici test DB'si ortak tabana döndürülerek fixture düzeltildi. Kaydı silme, kuralları gevşetme veya test kaldırma yapılmadı. Son koşular tüm bu senaryoları yeniden yürüttü.

[RTM eki](../02_Test_Planning/Integration_Traceability.json) 93 özgün kimliği ve 36 AC'yi son yürütmelere, yeni hesap/migration/kota testlerini de entegrasyon kontrollerine bağlar. NFR-04/BG-02 **Not Run**: gerçek beş katılımcı yok. Boş [insan değerlendirme formu](../06_Validation/DEGERLENDIRME_KAYDI.md) ve önceki kullanılabilirlik planı korunur. İşveren v1.0, bağımsız UAT ve insan PR incelemesi yapılmış sayılmaz. Önceki PDF/XLSX ve Improvement kanıtları önceki sürüme aittir; güncel entegrasyon karşılığı bu rapor ve RTM ekidir.

## Yeniden çalıştırma

Kök dizinden, mevcut `.venv314` ortamıyla:

```bash
export DJANGO_DEBUG=1
.venv314/bin/python 03_Application/src/manage.py test apps.accounts apps.rooms apps.appointments --verbosity 2
.venv314/bin/python 03_Application/src/manage.py makemigrations --check --dry-run
PLAYWRIGHT_BROWSERS_PATH=/private/tmp/faculty-audit/browsers PLAYWRIGHT_BROWSER=chromium PLAYWRIGHT_BROWSER_PATH='/private/tmp/faculty-audit/browsers/chromium-1255/chrome-mac-arm64/Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing' .venv314/bin/python 03_Application/src/manage.py test apps.appointments.browser_tests
PLAYWRIGHT_BROWSERS_PATH=/private/tmp/faculty-audit/browsers PLAYWRIGHT_BROWSER=firefox .venv314/bin/python 03_Application/src/manage.py test apps.appointments.browser_tests
```

PostgreSQL yarışları için ayrı yerel veritabanını `POSTGRES_DB`, `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_HOST`, `POSTGRES_PORT` ile seçin. Bu oturumda kendi izole kümesi 55439 portunda kullanıldı. Genel yeni kurulum/Playwright/yük/üretim ortam ayarları [README](../README.md) içindedir; eski kanıt dizinine yeniden çıktı yazmayın. Yerel inceleme sunucusu sentetik dosya `/private/tmp/faculty-audit/integration-review-c961602.sqlite3` kullanır; sunucu durdurulduysa:

```bash
DJANGO_DEBUG=1 SQLITE_PATH=/private/tmp/faculty-audit/integration-review-c961602.sqlite3 .venv314/bin/python 03_Application/src/manage.py runserver 127.0.0.1:8000
```

Öğrenci kayıt ekranını kullanabilir. Yönetici kendi yerel parolasını `createsuperuser` ile belirler; depoda ortak giriş parolası yoktur. Akademisyen yönetim panelinden açılır. Git yedeği veri yedeği değildir; gerçek şema geçişi öncesinde ayrı veri yedeği alın.
