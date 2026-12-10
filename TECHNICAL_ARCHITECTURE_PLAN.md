# TEKNİK MİMARİ VE TEST EDİLEBİLİRLİK PLANI

> **10.12.2026 güncel durum:** Aşağıdaki metin 08.12.2026 tarihli plan/analiz kaydıdır. Gerçek uygulama, test ve teslim durumu [iyileştirme değerlendirmesinde](08_Final_Assessment/IMPROVEMENT_ASSESSMENT.md) ve README içinde yer alır. Kaynakta 36 AC vardır; önceki 35 sayısı tarihli analiz hatasıdır. İşveren onayı ve bağımsız insan kabulü beklemektedir.

> **Proje:** Fakülte Çalışma Odası ve Akademisyen Randevu Sistemi  
> **Belge Türü:** Aşama 1 — Teknik Mimari, Veritabanı ve Kalite Altyapısı Planı  
> **Hazırlayan Ekip:** Zeynep Bahar Evcil (2312721063), Dilara Bebek (2212721018)  
> **Tarih:** 08.12.2026  
> **Not:** Bu belge yalnızca mimari tasarım planıdır; Aşama 1 kapsamında uygulama kodu yazılmamış ve bağımlılık kurulmamıştır.

---

## 1. Teknoloji Yığını Değerlendirmesi

Önerilen teknoloji yığını, hem işveren gereksinimlerine (v0.1) hem de ders yönergesindeki doğrulama/geçerleme hedeflerine (statik analiz, kapsam ölçümü, CI, yük testi, tarayıcı E2E testi) yüksek düzeyde uygundur. Gereksiz mikroservis, ayrı SPA framework veya ücretli/harici servis kullanılmayacaktır.

| Bileşen | Önerilen Araç | Değerlendirme ve Karar | Gerekçe / Ek Not |
| :--- | :--- | :--- | :--- |
| **Dil** | Python 3.12+ | **Uygun — Kabul** | Okunabilir, ekipçe açıklanması kolay, test ve statik analiz ekosistemi güçlü. *(Not: Mevcut yerel bilgisayarda henüz kurulu değil; Aşama 3'te kurulmalıdır.)* |
| **Web Framework** | Django 5.1+ | **Uygun — Kabul** | Yerleşik kimlik doğrulama, PBKDF2/Argon2 şifre özetleme (NFR-02), CSRF koruması, ORM, şablon motoru ve `transaction.atomic()` desteği tek çatıda. |
| **Veritabanı** | PostgreSQL 16+ | **Uygun — Kabul (Kritik)** | BR-01 eş zamanlı rezervasyon kilitlemesi (`SELECT ... FOR UPDATE`), **Partial Unique Index** ve NFR-01 (20 eş zamanlı kullanıcı) için şarttır. SQLite eş zamanlı yazmada yetersizdir. *(Mevcut bilgisayarda henüz kurulu değil; Aşama 3'te PostgreSQL veya Docker Postgres kurulmalıdır.)* |
| **DB Sürücüsü** | `psycopg[binary]` (Ek) | **Eklenmesi Önerilir** | Django 5 ile PostgreSQL 16 bağlantısı için standart, C derleyicisi gerektirmeyen hızlı sürücü. |
| **Ön Yüz** | Django Templates + HTML5 + CSS3 + Bootstrap 5 + Minimal JS | **Uygun — Kabul** | Ayrı frontend build/API katmanı olmadan hızlı geliştirme, sunucu tarafı doğrulama ile NFR-06 uyumu, Chrome/Firefox 1366×768+ kararlılığı. |
| **Birim & Entegrasyon Testi** | `pytest` + `pytest-django` | **Uygun — Kabul** | Parametreli testler (EP/BVA için ideal), temiz fixture yapısı, Django test DB desteği. |
| **Deterministik Zaman Testi** | `freezegun` (Ek) | **Eklenmesi Önerilir** | BR-03 (14:30 vs 14:00, Dün/Bugün/+7/+8), BR-05 (61/60/59 dk), BR-08 (15 dk kilit) ve otomatik durum geçişlerini (`Tamamlandı`, `Süresi Doldu`) saatten bağımsız ve deterministik test etmek için gereklidir. |
| **Sistem / E2E Testi** | Playwright (`pytest-playwright`) | **Uygun — Kabul** | Gerçek Chromium/Firefox tarayıcısında 8+ fonksiyonel uçtan uca senaryo, ekran görüntüsü kanıtı üretimi. |
| **Kapsam Ölçümü** | `Coverage.py` (`pytest-cov`) | **Uygun — Kabul (Kısıt Notuyla)** | Statement ve Branch coverage ölçer; ancak satır/deyim farkı ve birleşik oran tuzağı Bölüm 7'de açıklandığı şekilde yönetilecektir. |
| **Statik Analiz** | `Ruff` + `Radon` + `Bandit` | **Uygun — Kabul (+ `pylint` önerisi)** | Ruff (lint, code smells, `E702` tek satırda çoklu deyim yasağı), Radon (LOC, Cyclomatic Complexity, Maintainability Index), Bandit (güvenlik). **Not:** Kod tekrarı (duplicate code) bu üç araçta doğrudan yoktur; yalnızca `R0801` (duplicate-code) ölçümü için `pylint --disable=all --enable=duplicate-code` eklenmesi veya kapsam dışı bırakılırsa Yönerge 4.4 gereği gerekçelendirilmesi önerilir. |
| **Performans / Yük Testi** | Locust | **Uygun — Kabul** | NFR-01 (20 eş zamanlı kullanıcı, 5 dk, p95 ≤ 2 sn) için Python tabanlı senaryo yazımı ve HTML/CSV rapor çıktısı. |
| **CI Otomasyonu** | GitHub Actions | **Uygun — Kabul** | Push ve PR tetiklemeli PostgreSQL servisli pipeline: Ruff + Bandit + Radon + pytest + coverage raporu. |

---

## 2. Modüler Uygulama Mimarisi

İşveren belgesi Bölüm 1.2'de tanımlanan **4 ana modül**, Django'nun standart uygulama (app) yapısıyla birebir eşleştirilecek; ortak altyapı ise `core` uygulamasında toplanacaktır.

```text
03_Application/
├── src/
│   ├── manage.py
│   ├── config/                     # Proje ayarları, URL yönlendirme, WSGI
│   │   ├── settings.py             # Ortam değişkenleri, Europe/Istanbul, STUDENT_EMAIL_DOMAIN
│   │   ├── urls.py                 # Özel 403/404/500 handler tanımları dahil
│   │   └── wsgi.py
│   ├── apps/
│   │   ├── core/                   # Ortak altyapı
│   │   │   ├── clock.py            # Merkezi saat soyutlaması (now(), today())
│   │   │   ├── decorators.py       # @role_required, pasif kullanıcı oturum kontrolü
│   │   │   ├── exceptions.py       # DomainValidationError, ConflictError, AuthorizationError
│   │   │   └── views.py            # 403, 404, 500 özel Türkçe hata sayfaları (NFR-06)
│   │   ├── accounts/               # Modül 1: Kimlik Doğrulama (FR-01..FR-04, BR-08)
│   │   │   ├── models.py           # CustomUser (role, faculty, failed_attempts, locked_until)
│   │   │   ├── services.py         # register_student, authenticate_with_lockout, validate_password
│   │   │   ├── forms.py            # Türkçe alan bazlı hata mesajlı formlar
│   │   │   └── views.py            # E-01 Giriş/Kayıt/Çıkış
│   │   ├── rooms/                  # Modül 2: Oda Rezervasyonu (FR-05..FR-09, BR-01..BR-06)
│   │   │   ├── models.py           # Faculty, Room, Reservation, ReservationSlot
│   │   │   ├── services.py         # get_daily_slots, create_reservation, cancel_reservation, sync_completed
│   │   │   ├── forms.py
│   │   │   └── views.py            # E-02, E-03, E-04 (oda bölümü)
│   │   ├── appointments/           # Modül 3: Akademisyen Randevusu (FR-10..FR-13, BR-05, BR-07)
│   │   │   ├── models.py           # OfficeHourBlock, AppointmentSlot, Appointment
│   │   │   ├── services.py         # create/update/delete_block, request_appointment, approve/reject/cancel
│   │   │   ├── forms.py
│   │   │   └── views.py            # E-04 (randevu bölümü), E-05, E-06
│   │   └── management/             # Modül 4: Yönetim Paneli (FR-14..FR-17)
│   │       ├── services.py         # faculty/room CRUD, close/reopen_room, create_academic, toggle_user
│   │       ├── forms.py
│   │       └── views.py            # E-07 Yönetici Paneli
│   ├── templates/                  # Bootstrap 5 tabanlı açık renk kurumsal şablonlar
│   └── static/                     # Özel minimal CSS ve JS
├── tests/
│   ├── unit/                       # ≥15 birim testi (services, validators, state transitions)
│   ├── integration/                # ≥6 entegrasyon testi (DB, concurrency, RBAC, cascade)
│   ├── system/                     # ≥8 Playwright fonksiyonel E2E + güvenlik + hata sayfası testi
│   └── performance/                # Locust yük testi (locustfile.py) ve sentetik veri üretici
├── pyproject.toml                  # Ruff, pytest, coverage ayarları
├── requirements.txt                # Uygulama bağımlılıkları
└── requirements-dev.txt            # Test, statik analiz ve yük testi bağımlılıkları
```

### 2.1. Servis Katmanı (Service Layer) İlkesi
Tüm iş kuralları (`BR-01` – `BR-08`), durum geçişleri (Tablo 9) ve veri doğrulamaları Django `views.py` dosyaları yerine saf Python/ORM fonksiyonları olarak `services.py` dosyalarında yazılacaktır.
- **Avantaj 1 (Test Edilebilirlik):** Birim testleri HTTP katmanına ihtiyaç duymadan doğrudan iş kurallarını milisaniyeler içinde test edebilir.
- **Avantaj 2 (Tutarlılık):** Hem web formu hem de test/komut çağrıları aynı iş kuralından geçer; kurallar asla atlanamaz.
- **Avantaj 3 (Anlaşılabilirlik ve Sunum):** Her iş kuralı açıkça isimlendirilmiş tek bir fonksiyonda yaşar; sunumda her ekip üyesi kodu kolayca açıklayabilir.

---

## 3. Veritabanı Tasarımı (PostgreSQL)

### 3.1. Varlık-İlişki Özeti

1. **`accounts_user` (CustomUser — `AbstractBaseUser`, `PermissionsMixin`)**
   - `id` (PK), `email` (Unique, lowercase normalized), `first_name` (50), `last_name` (50)
   - `role` (`STUDENT`, `ACADEMIC`, `ADMIN`)
   - `faculty` (FK → `rooms_faculty`, NULLABLE — Akademisyenler için zorunlu, `ON DELETE PROTECT`)
   - `is_active` (Boolean, default `True` — FR-04/FR-16)
   - `failed_login_attempts` (PositiveSmallInteger, default `0` — BR-08)
   - `locked_until` (DateTimeField, NULLABLE — BR-08)
   - `created_at` (DateTimeField)

2. **`rooms_faculty`**
   - `id` (PK), `name` (Unique, 120), `created_at`

3. **`rooms_room`**
   - `id` (PK), `faculty` (FK → `rooms_faculty`, `ON DELETE PROTECT`)
   - `name` (100), `capacity` (PositiveSmallInteger, `CheckConstraint: 1 <= capacity <= 12` — FR-14)
   - `is_closed` (Boolean, default `False` — FR-15)
   - `UniqueConstraint(fields=['faculty', 'name'])`

4. **`rooms_reservation`**
   - `id` (PK), `reference_code` (Unique, ör. `RZV-20261210-0001` — FR-07 rezervasyon numarası)
   - `student` (FK → `accounts_user`, `ON DELETE PROTECT`)
   - `room` (FK → `rooms_room`, `ON DELETE PROTECT`)
   - `reservation_type` (`INDIVIDUAL`, `TEAM`)
   - `attendee_count` (PositiveSmallInteger — Bireysel=1, Ekip=2..kapasite)
   - `date` (DateField — Türkiye tarihi)
   - `start_hour` (PositiveSmallInteger — `8..21`)
   - `duration_hours` (PositiveSmallInteger — `1..3`, `CheckConstraint: start_hour + duration_hours <= 22`)
   - `status` (`ACTIVE`, `CANCELLED_BY_STUDENT`, `CANCELLED_BY_ADMIN`, `COMPLETED`)
   - `created_at`, `updated_at`
   - **İndeksler (NFR-01):** `(room, date, status)`, `(student, status)`, `(date, status)`

5. **`rooms_reservationslot`** *(Eş zamanlılık ve 0 çift kayıt garantisi için kritik tablo)*
   - `id` (PK), `reservation` (FK → `rooms_reservation`, `ON DELETE CASCADE`)
   - `room` (FK → `rooms_room`)
   - `date` (DateField)
   - `start_hour` (PositiveSmallInteger — `8..21`)
   - `is_active` (Boolean, default `True`)
   - **PostgreSQL Partial Unique Constraint:**
     ```sql
     UNIQUE (room_id, date, start_hour) WHERE is_active = TRUE
     ```
   - Rezervasyon iptal edildiğinde veya tamamlandığında ilgili slot satırlarının `is_active` alanı `False` yapılır; böylece aynı dilim anında tekrar `Müsait` olur ve tarihçe korunur.

6. **`appointments_officehourblock`**
   - `id` (PK), `academic` (FK → `accounts_user`, `ON DELETE PROTECT`)
   - `date` (DateField)
   - `start_time` (TimeField — `>= 08:00`)
   - `end_time` (TimeField — `<= 18:00`, `(end - start) % 20dk == 0`, `<= 240dk`)
   - `created_at`, `updated_at`

7. **`appointments_appointmentslot`** *(Ofis saati bloğunun otomatik üretilen 20 dk'lık parçaları)*
   - `id` (PK), `block` (FK → `appointments_officehourblock`, `ON DELETE CASCADE`)
   - `academic` (FK → `accounts_user`)
   - `date` (DateField), `start_time` (TimeField), `end_time` (TimeField)
   - `UniqueConstraint(fields=['academic', 'date', 'start_time'])`

8. **`appointments_appointment`**
   - `id` (PK)
   - `slot` (FK → `appointments_appointmentslot`, `ON DELETE SET NULL`, NULLABLE — blok silinse dahi öğrencinin geçmişinde `İptal Edildi` kaydı korunur!)
   - `student` (FK → `accounts_user`, `ON DELETE PROTECT`)
   - `academic` (FK → `accounts_user`, `ON DELETE PROTECT`)
   - `appointment_date` (DateField), `start_time` (TimeField), `end_time` (TimeField) *(blok silindiğinde de öğrencinin geçmişinde tarih/saat görünsün diye denormalize edilir)*
   - `topic` (CharField, 200 — servis katmanında 10–200 karakter doğrulanır)
   - `status` (`REQUESTED`, `APPROVED`, `REJECTED`, `CANCELLED`, `EXPIRED`, `COMPLETED`)
   - `created_at`, `updated_at`
   - **PostgreSQL Partial Unique Constraints:**
     1. Aynı randevu dilimine aynı anda yalnızca 1 aktif/bekleyen randevu (UC-04 4b):
        ```sql
        UNIQUE (slot_id) WHERE status IN ('REQUESTED', 'APPROVED')
        ```
     2. BR-07 garantisi — aynı öğrenci, aynı akademisyen, aynı gün en fazla 1 bekleyen/onaylı randevu:
        ```sql
        UNIQUE (student_id, academic_id, appointment_date) WHERE status IN ('REQUESTED', 'APPROVED')
        ```

---

## 4. İşlem Bütünlüğü ve Eş Zamanlılık Stratejisi (BG-01, BR-01, BR-06, BR-07)

Aynı oda/saat dilimine aynı milisaniyede iki istek geldiğinde **0 çift kayıt** (BG-01) sağlamak için **3 katmanlı savunma** uygulanacaktır:

1. **Uygulama Düzeyinde Atomik İşlem ve Satır Kilidi:**
   - Oda rezervasyonunda `with transaction.atomic():` bloğu içinde önce `Room.objects.select_for_update().get(pk=room_id)` ve `User.objects.select_for_update().get(pk=student_id)` kilitlenir (deadlock önlemek için her zaman sabit kilit sırası: önce `User`, sonra `Room`).
   - Randevu talebinde `with transaction.atomic():` içinde `User.objects.select_for_update()` ve `AppointmentSlot.objects.select_for_update()` kilitlenir.
2. **Veritabanı Düzeyinde Partial Unique Index:**
   - Uygulama katmanında beklenmedik bir yarış durumu (race condition) oluşsa bile PostgreSQL, `rooms_reservationslot` ve `appointments_appointment` üzerindeki partial unique kısıtlarıyla ikinci isteği fiziksel olarak reddeder (`IntegrityError`).
3. **Kullanıcı Dostu Hata Dönüşümü:**
   - Servis katmanı `IntegrityError` istisnasını yakalar ve kullanıcıya teknik hata yerine Türkçe iş kuralı mesajı döner: *"Seçtiğiniz saat dilimi az önce başka bir öğrenci tarafından rezerve edildi."*

---

## 5. Güvenlik ve Yetkilendirme Mimarisi (NFR-02, NFR-03, NFR-06, BR-08)

- **Şifre Güvenliği (NFR-02):** Django'nun `PBKDF2PasswordHasher` (SHA-256, yüksek iterasyon, rastgele tuz) mekanizması kullanılır. Düz metin şifre hiçbir yerde saklanmaz veya loglanmaz.
- **Hesap Kilitleme (BR-08):** Hatalı girişte `failed_login_attempts += 1`. Değer `5`'e ulaştığında `locked_until = clock.now() + timedelta(minutes=15)` atanır. `clock.now() < locked_until` olduğu sürece doğru şifre girilse bile giriş reddedilir. Süre dolduğunda sayaç sıfırlanır. Başarılı girişte `failed_login_attempts = 0` ve `locked_until = None` yapılır.
- **Rol Bazlı Erişim Kontrolü (FR-04, NFR-03):**
  - Tüm korumalı görünümler `@login_required` ve `@role_required(...)` dekoratörleriyle korunur.
  - Pasifleştirilmiş (`is_active=False`) bir kullanıcının mevcut oturumu, özel bir middleware ile bir sonraki istekte otomatik sonlandırılır ve giriş ekranına yönlendirilir.
  - Nesne düzeyinde sahiplik kontrolü (IDOR önleme): Rezervasyon/randevu iptalinde `obj.student_id == request.user.id`, randevu onay/reddinde `obj.academic_id == request.user.id` kontrol edilir; ihlalde **HTTP 403 Forbidden** ve Türkçe yetki uyarısı döner.
- **Web Güvenliği ve Hata Yönetimi (NFR-06):**
  - Tüm POST formlarında Django CSRF token zorunludur.
  - Django şablon auto-escaping ile XSS, ORM parametreli sorgular ile SQL Injection engellenir.
  - `DEBUG=False` ortamında özel `403.html`, `404.html` ve `500.html` şablonları kullanılır; hiçbir teknik yığın izi (traceback) kullanıcıya gösterilmez.
- **Yapılandırılabilir E-posta Uzantısı (Bölüm 1.5):** `STUDENT_EMAIL_DOMAIN` ortam değişkeninden (`.env` / `settings.py`, varsayılan `@ogr.universite.edu.tr`) okunur.

---

## 6. Türkiye Saat Dilimi ve Deterministik Zaman Yaklaşımı

- **Saat Dilimi:** `settings.py` içinde `USE_TZ = True` ve `TIME_ZONE = "Europe/Istanbul"` (UTC+3) tanımlanır. Tüm tarih/saat kontrolleri istemci tarayıcısı yerine **sunucu saatini** esas alır (SRS Bölüm 2.2).
- **Merkezi Saat Servisi (`apps/core/clock.py`):** Doğrudan `datetime.now()` çağrısı yasaklanır; tüm servisler `clock.now()` (`timezone.localtime(timezone.now())`) ve `clock.today()` fonksiyonlarını kullanır.
- **Deterministik Testler:** `pytest` testlerinde `freezegun` (`@freeze_time("2026-12-10 14:30:00+03:00")`) kullanılarak tüm sınır değerler (BR-03: 14:30'da 14:00 dilimi; BR-05: 61/60/59 dk; BR-08: 14:59 vs 15:00 dk kilit) günün hangi saatinde çalıştırılırsa çalıştırılsın %100 aynı sonucu verir.
- **Zaman Tabanlı Durum Geçişleri (Tablo 9):**
  - Harici zamanlayıcı (Celery/Redis/cron) karmaşıklığına girmeden, **tembel senkronizasyon (lazy synchronization)** yaklaşımı uygulanır:
    - Rezervasyonlar okunmadan/oluşturulmadan önce bitiş saati geçmiş `ACTIVE` kayıtlar atomik `UPDATE` ile `COMPLETED` yapılır ve `ReservationSlot.is_active = False` güncellenir.
    - Randevular okunmadan/oluşturulmadan önce başlangıç saati geçmiş `REQUESTED` kayıtlar `EXPIRED`, bitiş saati geçmiş `APPROVED` kayıtlar `COMPLETED` yapılır.
  - Bu yaklaşım sıfır ek altyapı gerektirir, sunucu yeniden başlatılsa dahi tutarlıdır ve `freezegun` ile anında test edilebilir.

---

## 7. Coverage.py Kapsam Ölçümü ve Doğruluk Garantisi

Yönerge Bölüm 7 uyarınca *"Kapsam aracı yalnızca satır kapsamı veriyorsa bu değer statement coverage olarak sunulmaz; kullanılan kapsam türü ve sınırlılığı belirtilir."*

**Coverage.py Teknik Analizi:**
1. Python `coverage.py` aracı, çalıştırılabilir deyimleri (executable statements) kaynak kod satırlarıyla eşleyerek izler (`num_statements`, `covered_lines`). Boş satırlar, yorumlar ve çok satırlı bir deyimin devam satırları tek bir deyim olarak sayılır.
2. **Sınırlılık:** Aynı satıra noktalı virgül (`;`) ile birden fazla deyim yazılırsa `coverage.py` bunu tek deyim olarak sayar.
3. **Çözümümüz:**
   - `pyproject.toml` içinde Ruff **`E702`** kuralı (tek satırda birden fazla deyim yasağı) zorunlu tutulacaktır. Böylece uygulama kodunda **her çalıştırılabilir satır tam olarak 1 deyime** karşılık gelir.
   - `coverage.py` her zaman `branch = true` ile çalıştırılacaktır.
   - `coverage.py`'nin varsayılan konsol çıktısındaki `Cover` sütunu birleşik `(deyim + dal)` oranını verir; bu oran doğrudan Statement veya Branch Coverage olarak raporlanmayacaktır. Bunun yerine `coverage json` çıktısından:
     - **Statement Coverage (%)** = `covered_lines / num_statements * 100`
     - **Branch Coverage (%)** = `covered_branches / num_branches * 100`
     ham pay/payda sayılarıyla ayrı ayrı hesaplanıp raporlanacak ve yukarıdaki araç sınırlılığı raporda şeffaf biçimde açıklanacaktır.
   - **Dışlanan Dosyalar (Yönerge 5):** Yalnızca öğrenciye ait uygulama kodu ölçülür; `migrations/`, `manage.py`, `wsgi.py`, `tests/` dışlanır ve gerekçesi `Unit_Test_Report.pdf` içinde yazılır.

---

## 8. Arayüz Tasarım Mimarisi (UI/UX)

- **Tasarım Dili:** Açık renk ağırlıklı kurumsal arayüz (beyaz/açık gri zemin, lacivert birincil vurgu `#1B3A5C`, Bootstrap 5.3 yerel/statik kopya, gereksiz animasyonsuz).
- **Erişilebilirlik ve Ayırt Edicilik:** Saat tablosunda durumlar yalnızca renkle değil, metin etiketi ve ikonla da ayrılır:
  - `Müsait` (açık yeşil rozet + seçilebilir)
  - `Dolu` (açık kırmızı/gri rozet + pasif)
  - `Kapalı` (koyu gri rozet + pasif)
  - `Geçmiş` (soluk gri + pasif)
- **Test Edilebilirlik:** Tüm kritik buton, form alanı ve durum rozetlerine kararlı `data-testid` öznitelikleri eklenerek Playwright sistem testlerinin kırılganlığı önlenir.

---

## 9. Mevcut Geliştirme Ortamı Tespiti (08.12.2026)

Aşama 1 sırasında yapılan salt-okunur ortam kontrolünde yerel makinede şu durum tespit edilmiştir (Aşama 1 kuralı gereği herhangi bir kurulum yapılmamıştır):
- **Git & GitHub CLI (`gh`):** Kurulu; ancak `git config` (`user.name`/`user.email`) tanımlı değil ve `gh auth login` yapılmamış.
- **Python 3.12+:** Kurulu değil (`python` komutu bulunamadı; yalnızca Windows Store kısayolu mevcut).
- **PostgreSQL 16+:** Kurulu değil (`psql` komutu bulunamadı).
- **Node.js:** Kurulu (`C:\Program Files\nodejs\node.exe`).

**Aşama 3 Ön Koşulu:** Geliştirmeye başlamadan önce yerel makinede Python 3.12+, PostgreSQL 16+ (veya Docker PostgreSQL) ve her iki ekip üyesinin kendi GitHub hesaplarıyla Git kimlik yapılandırması tamamlanacaktır.
