> Güncel teslim notu: 12.12.2026 güncel durum: işverenlerin ortak nihai kararı Kabul. SRS v1.0, RR-01–RR-05 ve CR-03 onaylıdır. Bağımsız UAT 5 Pass / 0 Fail / 0 Blocked / 0 Not Run; yeniden değerlendirmede yeni bağımsız test yapılmadı. Gerçek Gmail teslimi, doğrulama ve öğrenci girişi teyit edildi; tekrar gönderim yapılmadı. PR #22 ve #23 main dalına birleştirildi. Main referansı cac06977943f95adf7e92ff0e5ab1191b9459ebc. Merge sonrası CI #54 başarılı (test, Chromium, Firefox). v1.1-teslim.2 bu main commit’ini gösterir. Bu belge düzeltmeleri ayrı PR ile sunulur; mevcut etiketler değişmez. Yeni nihai etiket ancak düzeltme PR’sinin merge işleminden sonra oluşturulabilir.
> Aşağıdaki önceki aşama ve inceleme kayıtları tarihseldir; eski bekleyen işlemler güncel yapılacaklar listesi değildir.

# GELİŞTİRME VE V&V YOL HARİTASI (11 AŞAMA)

> **10.12.2026 güncel durum:** Aşağıdaki metin 08.12.2026 tarihli plan/analiz kaydıdır. Gerçek uygulama, test ve teslim durumu [iyileştirme değerlendirmesinde](08_Final_Assessment/IMPROVEMENT_ASSESSMENT.md) ve README içinde yer alır. Kaynakta 36 AC vardır; önceki 35 sayısı tarihli analiz hatasıdır. İşveren onayı ve bağımsız insan kabulü beklemektedir.

> **Proje:** Fakülte Çalışma Odası ve Akademisyen Randevu Sistemi  
> **Başlangıç Tarihi:** 08.12.2026 | **Final Teslim Tarihi:** 12.12.2026 | **Sunum Tarihi:** 17.12.2026  
> **Kritik Takvim Uyarısı:** Bugün **08.12.2026** itibarıyla final teslimine yalnızca **4 takvim günü** kalmıştır. Yönerge Bölüm 9.1'deki sıralı süreç (`SRS ve inceleme → STP/test tasarımı → v1.0 ve testler → çapraz grup UAT → v1.1 ve regresyon → final teslimi`) bozulmadan ancak yüksek disiplinli paralel çalışma ve sıkıştırılmış kilometre taşlarıyla tamamlanabilir.

---

## 1. Aşama Bazlı Plan, Bağımlılıklar ve Kabul Kriterleri

### Aşama 1: Gereksinim Analizi ve Teknik Planlama *(Mevcut Aşama — 08.12.2026)*
- **Bağımlılıklar:** Yönerge PDF'i ve İşveren v0.1 DOCX belgesi.
- **Beklenen Çıktılar:** `PROJECT_ANALYSIS.md`, `REQUIREMENTS_GAP_ANALYSIS.md`, `TECHNICAL_ARCHITECTURE_PLAN.md`, `DEVELOPMENT_ROADMAP.md`, `TEAM_TASK_DISTRIBUTION.md`, `DELIVERABLE_CHECKLIST.md`, `AI_USAGE_LOG.md`.
- **Kabul Kriterleri:**
  - FR-01..FR-17, NFR-01..NFR-06, BR-01..BR-08, US-01..US-10, UC-01..UC-05 ve durum geçişlerinin tamamı analiz edilmiş olmalı.
  - Kaynak belgeler değiştirilmemiş, sahte v1.0 üretilmemiş olmalı.
  - Geliştirici ekip onayı ve işveren netleştirme sorularının iletilmesi.

### Aşama 2: Test Planı, Risk Analizi, Test Tasarımları ve RTM *(08.12.2026)*
- **Bağımlılıklar:** Aşama 1 onayı; mümkünse işveren v1.0 yanıtları (v1.0 gecikirse v0.1 baz alınır ve v1.0 geldiğinde sürümlenerek güncellenir).
- **Beklenen Çıktılar (`02_Test_Planning/`):**
  - `Software_Test_Plan.pdf` (STP — Yönerge 3.1'deki tüm zorunlu başlıklar)
  - `Risk_Analysis.xlsx` (Risk ID, Olasılık 1–5, Etki 1–5, Skor, Önlem, Sorumlu)
  - `Test_Cases.xlsx` (EP, BVA, Decision Table, State Transition tasarım tabloları + tüm test senaryoları; yürütme sütunları başlangıçta `Not Run`)
  - `Traceability_Matrix.xlsx` (FR-01..FR-17 ve NFR-01..NFR-06 ↔ US/AC ↔ Test ID çift yönlü eşleşme, %100 gereksinim kapsamı)
  - `Test_Data/` (sentetik, kişisel veri içermeyen örnek test verisi planı/JSON)
- **Kabul Kriterleri:**
  - Yönerge 3.1 kuralı: **İlk STP ve gereksinim tabanlı test tasarımları uygulama kodu yazılmadan önce GitHub'a commit edilmelidir.**
  - Her zorunlu kara kutu tekniği (EP, BVA, Decision Table, State Transition) için en az 1 tasarım tablosu/diyagramı mevcut olmalı.

### Aşama 3: GitHub ve Geliştirme Altyapısı *(08.12.2026 – 09.12.2026)*
- **Bağımlılıklar:** Aşama 2 çıktılarının hazır olması; yerel ortamda Python 3.12+, PostgreSQL 16+ ve GitHub erişiminin kurulması.
- **Beklenen Çıktılar:**
  - GitHub deposu oluşturma/bağlama (ders sorumlusunun erişimine açık, her iki öğrenci collaborator), branch stratejisi (`main` korumalı, `feat/*`, `fix/*`, `docs/*`).
  - Yönerge Bölüm 8 klasör iskeleti (`01_Requirements/` .. `08_Final_Assessment/`, `.github/workflows/`, `README.md`).
  - `02_Test_Planning/` dosyalarının koddan önce ilk commit olarak pushlanması.
  - Django proje iskeleti (`03_Application/src/`), `pyproject.toml`, `requirements.txt`, `requirements-dev.txt`, `.env.example`, PostgreSQL bağlantısı, `apps/core/clock.py` ve temel GitHub Actions CI iskeleti.
- **Kabul Kriterleri:**
  - Boş Django projesi PostgreSQL üzerinde ayağa kalkmalı, `pytest` ve `ruff` çalışmalı, CI pipeline GitHub Actions'ta yeşil çalışmalı.

### Aşama 4: Kimlik Doğrulama ve Yetkilendirme *(09.12.2026)*
- **Bağımlılıklar:** Aşama 3.
- **Kapsam:** `apps/accounts/` ve `apps/core/` — FR-01, FR-02, FR-03, FR-04, BR-08, NFR-02, NFR-03, NFR-06 (E-01 ekranı + özel 403/404/500 sayfaları).
- **Beklenen Çıktılar:** CustomUser modeli, kayıt/giriş/çıkış servisleri, 5 hatalı denemede 15 dk kilit, RBAC dekoratörleri, pasif kullanıcı oturum sonlandırma middleware'i, birim & entegrasyon testleri, PR + karşılıklı Code Review.
- **Kabul Kriterleri:** US-01 ve US-02 altındaki tüm AC'ler (AC-01.1..01.3, AC-02.1..02.4) ve BR-08 testleri geçmeli.

### Aşama 5: Oda Rezervasyon Sistemi *(09.12.2026 – 10.12.2026)*
- **Bağımlılıklar:** Aşama 4.
- **Kapsam:** `apps/rooms/` — FR-05, FR-06, FR-07, FR-08 (oda bölümü), FR-09, BR-01..BR-06 (E-02, E-03, E-04 ekranları).
- **Beklenen Çıktılar:** Faculty, Room, Reservation, ReservationSlot modelleri (partial unique index), 14 saatlik takvim görünümü, bireysel/ekip rezervasyonu, 60 dk iptal kuralı, `Tamamlandı` otomatik senkronizasyonu, eş zamanlı çakışma entegrasyon testi (BG-01), PR + Code Review.
- **Kabul Kriterleri:** US-03, US-04, US-05 tüm AC'leri geçmeli; eş zamanlı 2 istekten yalnızca 1'i başarılı olmalı (çift kayıt = 0).

### Aşama 6: Akademisyen Randevu Sistemi *(10.12.2026)*
- **Bağımlılıklar:** Aşama 4 (ve fakülte modeli için Aşama 5).
- **Kapsam:** `apps/appointments/` — FR-10, FR-11, FR-12, FR-13, BR-05, BR-07 (E-04 randevu bölümü, E-05, E-06 ekranları).
- **Beklenen Çıktılar:** OfficeHourBlock, AppointmentSlot (otomatik 20 dk dilimleme), Appointment modelleri (partial unique indexler), ofis saati CRUD ve blok silmede randevu iptali, talep/onay/red/iptal akışları, `Süresi Doldu`/`Tamamlandı` senkronizasyonu, PR + Code Review.
- **Kabul Kriterleri:** US-06, US-07, US-08 tüm AC'leri geçmeli.

### Aşama 7: Yönetici Paneli ve Arayüz Bütünlüğü *(10.12.2026)*
- **Bağımlılıklar:** Aşama 5 ve Aşama 6.
- **Kapsam:** `apps/management/` — FR-14, FR-15, FR-16, FR-17 (E-07 ekranı + tüm ekranlarda kurumsal Bootstrap 5 tutarlılığı ve Türkçe mesaj kontrolü).
- **Beklenen Çıktılar:** Fakülte/oda CRUD (silme kısıtları dahil), onaylı oda kapatma (ileri tarihli Aktif rezervasyonların toplu `Yönetici Tarafından İptal` geçişi) ve yeniden açma, akademisyen hesabı oluşturma, hesap pasifleştirme/aktifleştirme, fakülte/tarih filtreli ve sayfalanmış rezervasyon izleme ekranı, sentetik veri üretici (`seed_demo_data` ve `seed_perf_data`: ≥30 oda, ≥1.000 rezervasyon), PR + Code Review.
- **Kabul Kriterleri:** US-09 ve US-10 tüm AC'leri geçmeli; tüm 7 ekran (E-01..E-07) Chrome ve Firefox'ta 1366×768+ çözünürlükte sorunsuz çalışmalı.

### Aşama 8: Otomatik Testler, Statik Analiz, CI ve v1.0 Etiketi *(10.12.2026 – 11.12.2026)*
- **Bağımlılıklar:** Aşama 7.
- **Beklenen Çıktılar:**
  - ≥15 otomatik birim testi, ≥6 entegrasyon testi, ≥8 Playwright fonksiyonel sistem testi + güvenlik/kalıcılık/hata sayfası testleri.
  - Statement Coverage ≥ %80, Branch Coverage ≥ %70 (`Coverage_Report/` + `coverage.json` kanıtı).
  - `Ruff`, `Radon`, `Bandit` (ve `pylint duplicate-code`) ilk ölçüm → iyileştirme → yeniden ölçüm (`Static_Analysis_Report.pdf`).
  - Karşılıklı PR incelemelerinin derlenmesi (`Code_Review_Report.pdf`).
  - Locust 5 dk yük testi (20 eş zamanlı kullanıcı, ≥30 oda, ≥1000 rezervasyon — NFR-01) + 5 katılımcılı kullanılabilirlik testi (NFR-04).
  - GitHub Actions CI: en az 1 başarılı ve 1 başarısız (doğal yoksa ayrı test dalında açıkça etiketlenmiş kontrollü başarısızlık) çalıştırma kanıtı.
  - `Unit_Test_Report.pdf`, `Integration_Test_Report.pdf`, `System_Test_Report.pdf` (v1.0).
  - GitHub'da **`v1.0`** etiketi (tag) oluşturulması.
- **Kabul Kriterleri:** Tüm çıkış kriterleri ölçülmüş ve dürüstçe raporlanmış olmalı; uygulama bağımsız UAT için hazır olmalı.

### Aşama 9: Bağımsız Kullanıcı Kabul Testi (UAT) *(11.12.2026)*
- **Bağımlılıklar:** `v1.0` sürümü ve ders sorumlusunun eşleştirdiği bağımsız değerlendirici grup.
- **Beklenen Çıktılar (`06_Validation/`):**
  - Bağımsız grubun ≥5 kabul senaryosu üzerinden (geliştirici yönlendirmesi olmadan) yürüttüğü `UAT_Report.pdf` (Given–When–Then, gerçek sonuç, Pass/Fail, geri bildirim, kanıt, kabul/koşullu kabul/ret kararı, değerlendirici onayı, geliştirici ekip yanıtı).
  - Bulunan gerçek hataların GitHub Issues'a kaydedilmesi (`Bug_Report.xlsx` taslağı).
- **Kabul Kriterleri:** Değerlendirici grubun gerçek çıktıları ve onayı eksiksiz kaydedilmeli (asla geliştirici ekip tarafından uydurulmamalı).

### Aşama 10: Değişiklik Talebi, Hata Düzeltmeleri, Regresyon ve v1.1 *(11.12.2026 – 12.12.2026)*
- **Bağımlılıklar:** Aşama 9 (UAT sonuçları ve gerçek GitHub Issues).
- **Beklenen Çıktılar (`07_Defect_Management/`):**
  - En az 1 anlamlı `Change_Request.pdf` (gerekçe, etkilenen gereksinimler/modüller/testler, risk, onay).
  - Hata düzeltmeleri + GitHub Issues yaşam döngüsü (`New → Assigned → In Progress → Resolved → Retest → Closed`), `Bug_Report.xlsx`.
  - SRS/RTM/Test Cases güncellemeleri (aynı testin v1.0 ve v1.1 sonuçları ayrı satırlarda!).
  - Retest ile Regresyon Testinin (≥5 mevcut testin yeniden yürütülmesi) ayrı gösterildiği `Regression_Test_Report.pdf`.
  - GitHub'da **`v1.1`** etiketi oluşturulması ve CI'ın yeşil geçmesi.
- **Kabul Kriterleri:** Tüm düzeltmeler yeniden test edilmiş, regresyon yürütülmüş, v1.1 etiketlenmiş olmalı.

### Aşama 11: Final Raporları, Teslim Kontrolü ve Sunum Hazırlığı *(12.12.2026 → Sunum 17.12.2026)*
- **Bağımlılıklar:** Aşama 10 (`v1.1` commit SHA).
- **Beklenen Çıktılar (`08_Final_Assessment/` ve `README.md`):**
  - `Quality_Metrics_Report.pdf` (v1.0 vs v1.1 karşılaştırması: Test Pass Rate, Requirements Coverage, Defect Density, Defect Closure Rate, Statement & Branch Coverage, ham sayılar + Pass/Fail/Blocked/Not Run).
  - `VV_Summary_Report.pdf` (Doğrulama vs Geçerleme ayrımı, kalan riskler, kabul kararı, yüksek kapsamın hatasızlık garantisi olmadığı tartışması).
  - `Individual_Contributions.pdf` (her iki öğrencinin görevleri, PR/commit/Issue bağlantıları).
  - `AI_Usage_Declaration.pdf` (`AI_USAGE_LOG.md` kayıtlarından derlenen şeffaf beyan).
  - Güncel `README.md` (kurulum, çalıştırma, test komutları, araç sürümleri, doküman bağlantıları, v1.1 SHA).
- **Kabul Kriterleri:** `DELIVERABLE_CHECKLIST.md` %100 doğrulanmış, depo ders sorumlusunun erişimine açık, kişisel veri/gizli anahtar taraması temiz.

---

## 2. Sıkıştırılmış 4 Günlük Uygulama Takvimi (08–12 Aralık 2026)

| Tarih | Hedef Aşamalar | Kritik Kilometre Taşları ve Dış Bağımlılıklar |
| :--- | :--- | :--- |
| **08.12.2026 (Bugün)** | Aşama 1 + Aşama 2 + Aşama 3 (Başlangıç) | Aşama 1 onayı; işveren ekibine GAP listesinin iletilmesi ve **v1.0** talep edilmesi; STP, Risk, Test Cases ve RTM'nin koddan önce hazırlanması; Python/PostgreSQL/GitHub kurulumu. |
| **09.12.2026** | Aşama 3 (Tamam) + Aşama 4 + Aşama 5 | İlk test planı commit'i → Django iskeleti + CI → Kimlik doğrulama + Oda rezervasyonu (PR & Code Review dahil). |
| **10.12.2026** | Aşama 6 + Aşama 7 + Aşama 8 (Başlangıç) | Akademisyen randevusu + Yönetici paneli + arayüz cilası + Unit/Integration/Playwright testleri + Statik analiz (önce/sonra) + Locust. |
| **11.12.2026** | Aşama 8 (Tamam, `v1.0`) + Aşama 9 (UAT) + Aşama 10 (Başlangıç) | `v1.0` etiketi, 5 kişilik kullanılabilirlik testi, **bağımsız çapraz grup UAT**, GitHub Issues kayıtları, Change Request ve hata düzeltmeleri. |
| **12.12.2026 (Teslim)** | Aşama 10 (`v1.1`) + Aşama 11 | Retest + Regresyon, `v1.1` etiketi, `08_Final_Assessment/` PDF'leri, `README.md` ve depo teslimi (URL + v1.1 + SHA). |
| **13–17.12.2026** | Sunum Hazırlığı (`17.12.2026`) | Canlı demo provası, canlı test + CI çıktısı + hata/iyileştirme örneği + kalite metrikleri anlatımı ve bireysel soru hazırlığı. |

---

## 3. Kritik Takvim Riskleri ve Önlemler

| Risk | Olasılık | Etki | Önlem |
| :--- | :--- | :--- | :--- |
| **İşveren ekibinin v1.0 gereksinim onayını geciktirmesi** | Yüksek | Yüksek | GAP listesi bugün (08.12) yazılı iletilir; yanıt gelene kadar v0.1 + güvenli varsayımlarla ilerlenir, v1.0 geldiğinde farklar `Change_Request` veya `SRS` fark notuyla işlenir. |
| **Bağımsız UAT grubuyla eşleşme/zamanlama gecikmesi** | Yüksek | Yüksek | `v1.0` en geç 11.12 öğle saatine kadar dondurulup UAT grubuna test ortamı ve senaryo kılavuzu hazır verilir. |
| **Yerel ortamda Python & PostgreSQL kurulum gecikmesi** | Orta | Orta | Aşama 3 başında her iki ekip üyesi aynı Python 3.12 + PostgreSQL 16 (veya Docker Compose Postgres) kurulumunu tek komutluk rehberle eşzamanlı yapar. |
| **5 kişilik kullanılabilirlik testinin (NFR-04) son güne kalması** | Orta | Orta | 10.12 akşamı veya 11.12 sabahı `v1.0` hazır olur olmaz 5 gönüllü katılımcıyla 15'er dakikalık oturumlar tamamlanır. |
