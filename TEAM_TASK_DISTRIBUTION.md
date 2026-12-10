# EKİP GÖREV DAĞILIMI VE GITHUB ÇALIŞMA MODELİ

> **Proje:** Fakülte Çalışma Odası ve Akademisyen Randevu Sistemi  
> **Geliştirici ve QA Ekibi:**
> - **Üye A:** Zeynep Bahar Evcil (`2312721063`)
> - **Üye B:** Dilara Bebek (`2212721018`)  
> **Tarih:** 08.12.2026

---

## 1. Dengeli Görev ve Sorumluluk Dağılımı

İki ekip üyesi hem **geliştirme**, hem **test/QA**, hem de **dokümantasyon/inceleme** faaliyetlerinde dengeli (~%50 / %50) sorumluluk üstlenecektir. Her üye kendi yazdığı modüllerin birim/entegrasyon testlerinden sorumlu olurken, **diğer üyenin kodunu Pull Request üzerinden inceleyecek (Code Review)** ve sistem/kabul süreçlerinde ortak çalışacaktır.

| Alan / Aşama | Zeynep Bahar Evcil (2312721063) | Dilara Bebek (2212721018) |
| :--- | :--- | :--- |
| **Aşama 1–2 (Analiz & Test Planı)** | `Software_Test_Plan.pdf` (amaç, strateji, araçlar, ortam, giriş/çıkış), `Risk_Analysis.xlsx`, EP & BVA test tasarım tabloları | `Traceability_Matrix.xlsx` (RTM), Decision Table & State Transition tasarım tabloları, `Test_Cases.xlsx` ve `Test_Data/` |
| **Aşama 3 (Altyapı & CI)** | Django proje iskeleti, PostgreSQL yapılandırması, `apps/core/` (`clock.py`, hata sayfaları), `README.md` iskeleti | GitHub Actions CI workflow (`.github/workflows/ci.yml`), `pyproject.toml` (Ruff, pytest, coverage), branch koruma ve Issue etiketleri |
| **Aşama 4 (Kimlik Doğrulama)** | `apps/accounts/` (FR-01..FR-04, BR-08 kilitlenme, RBAC dekoratörleri, E-01) + ilgili Unit/Integration testleri | `apps/accounts/` PR Code Review + RBAC/Güvenlik (NFR-02, NFR-03) ek test senaryoları |
| **Aşama 5 (Oda Rezervasyonu)** | `apps/rooms/` (FR-05..FR-09, BR-01..BR-06, partial unique index, eş zamanlılık, E-02, E-03, E-04 oda) + Unit/Integration testleri | `apps/rooms/` PR Code Review + Playwright E2E oda rezervasyon & iptal senaryoları |
| **Aşama 6 (Akademisyen Randevusu)** | `apps/appointments/` PR Code Review + Playwright E2E akademisyen randevu senaryoları | `apps/appointments/` (FR-10..FR-13, BR-05, BR-07, 20 dk dilimleme, blok silme cascade, E-04 randevu, E-05, E-06) + Unit/Integration testleri |
| **Aşama 7 (Yönetici Paneli & UI)** | `apps/management/` PR Code Review + ortak Bootstrap 5 kurumsal şablonlar (`base.html`, navigasyon, 403/404/500) + `seed_perf_data` | `apps/management/` (FR-14..FR-17, fakülte/oda CRUD, oda kapatma, akademisyen ekleme, pasifleştirme, filtreleme, E-07) + Unit/Integration testleri |
| **Aşama 8 (Statik Analiz, Performans, Kullanılabilirlik)** | Locust yük testi (NFR-01) + `Unit_Test_Report.pdf` + `Coverage_Report/` + `Static_Analysis_Report.pdf` (önce/sonra) | Kullanılabilirlik testi koordinasyonu (NFR-04, 5 katılımcı) + `Integration_Test_Report.pdf` + `System_Test_Report.pdf` + `Code_Review_Report.pdf` |
| **Aşama 9–10 (UAT, Hata Yönetimi, Regresyon)** | Bağımsız UAT ortam hazırlığı, atanan GitHub Issues düzeltmeleri, `Change_Request.pdf` | `UAT_Report.pdf` geliştirici yanıtları, `Bug_Report.xlsx`, atanan GitHub Issues düzeltmeleri, `Regression_Test_Report.pdf` |
| **Aşama 11 (Final Raporları & Sunum)** | `Quality_Metrics_Report.pdf`, `AI_Usage_Declaration.pdf`, `Individual_Contributions.pdf` (kendi bölümü) | `VV_Summary_Report.pdf`, final RTM/Test Cases güncellemesi, `Individual_Contributions.pdf` (kendi bölümü), `README.md` final kontrolü |

---

## 2. GitHub Çalışma Modeli ve Dal (Branch) Stratejisi

### 2.1. Hesap ve Kimlik Kuralları
- **Her öğrenci kesinlikle kendi kişisel GitHub hesabını ve yerel `git config user.name` / `user.email` ayarını kullanacaktır.**
- Aynı bilgisayardan diğer üye adına commit atılmayacak, sahte commit/PR/Review/Issue üretilmeyecektir.
- Depo ders sorumlusunun erişimine açık olacaktır (özel depo kullanılırsa ders sorumlusu collaborator olarak eklenecektir).

### 2.2. Dal (Branch) ve Sürüm Etiketi Yapısı
- `main`: Her zaman kararlı, CI'dan geçmiş, doğrudan push yapılmayan ana dal.
- Özellik / doküman / hata dalları:
  - `docs/test-plan-and-rtm` (Koddan önce ilk STP, Risk, Test Cases, RTM commit'i)
  - `feat/core-and-accounts` (Zeynep)
  - `feat/ci-and-tooling` (Dilara)
  - `feat/rooms-booking` (Zeynep)
  - `feat/appointments` (Dilara)
  - `feat/management-panel` (Dilara)
  - `test/system-and-nfr` (Ortak / alt dallar)
  - `test/ci-failure-demo` *(Yalnızca doğal CI başarısızlığı oluşmazsa, Yönerge 5.3 gereği kontrollü başarısızlık kanıtı için ayrı dal — açıkça etiketlenir)*
  - `fix/issue-<no>-<kisa-ad>` (UAT ve değişiklik talebi düzeltmeleri)
- **Sürüm Etiketleri (Git Tags):**
  - `v1.0`: İlk çalışan, testleri ve statik analizi tamamlanmış sürüm (UAT öncesi).
  - `v1.1`: Bağımsız UAT, Change Request, hata düzeltmeleri ve regresyon testi sonrası final sürüm.

### 2.3. Pull Request ve Karşılıklı Code Review Süreci
- Her özellik veya hata düzeltmesi dalı `main` dalına **Pull Request (PR)** ile birleştirilir.
- **Kural:** Kendi PR'ını kimse tek başına onaylamaz. Zeynep'in açtığı PR'ı Dilara, Dilara'nın açtığı PR'ı Zeynep inceler.
- Her incelemede Yönerge 4.3 kontrol listesi uygulanır:
  1. Algoritmik doğruluk (BR-01..BR-08 ve sınır değerler)
  2. Okunabilirlik ve modülerlik
  3. Kod tekrarı
  4. Hata ve istisna yönetimi (NFR-06)
  5. Güvenlik (NFR-02, NFR-03, CSRF, IDOR, SQLi)
- Tüm inceleme yorumları, geliştirici yanıtları ve düzeltme commit'leri GitHub PR bağlantılarıyla `04_Static_Verification/Code_Review_Report.pdf` içine aktarılır.

---

## 3. GitHub Issues Tabanlı Hata Yönetimi (Yönerge 6.2)

- **Etiketler (Labels):**
  - **Severity:** `severity:critical`, `severity:high`, `severity:medium`, `severity:low`
  - **Priority:** `priority:P1`, `priority:P2`, `priority:P3`, `priority:P4`
  - **Durum / Akış:** `status:new`, `status:assigned`, `status:in-progress`, `status:resolved`, `status:retest`, `status:closed`, `status:reopened`
  - **Kaynak:** `source:uat`, `source:internal-test`, `type:change-request`
- **Zorunlu Issue Alanları:** Bug ID (`BUG-01`, ...), ilgili FR/NFR/TC, tespit edilen sürüm (`v1.0`), ortam, yeniden üretim adımları, beklenen/gerçek sonuç, severity, priority, sorumlu, kanıt (ekran görüntüsü/log), kök neden, düzeltme commit SHA, düzeltilen sürüm (`v1.1`), retest sonucu.
- **Dürüstlük Kuralı:** Hata sayısı kotası yoktur; yalnızca gerçekten gözlemlenen hatalar kaydedilir.

---

## 4. Bireysel Katkı Kanıtı ve Sunum Hazırlığı

Her iki öğrenci `08_Final_Assessment/Individual_Contributions.pdf` belgesinde kendi görevlerini, oluşturduğu dokümanları, gerçek commit/PR/Issue bağlantılarını ve yürüttüğü testleri raporlayacaktır. 17 Aralık 2026 sunumunda her iki öğrenci hem kendi yazdığı modülleri hem de uygulamanın genel mimarisini, canlı test/CI çalıştırmasını ve kalite metriklerini açıklayabilecek düzeyde hakimiyet sağlayacaktır.
