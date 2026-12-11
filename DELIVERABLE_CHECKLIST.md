# TESLİM KLASÖRLERİ VE ÇIKTI KONTROL LİSTESİ

> **Proje:** Fakülte Çalışma Odası ve Akademisyen Randevu Sistemi  
> **Esas Alınan Kaynak:** `VV FinalProjesi Yonerge (4).pdf` (Bölüm 2–9)  
> **Final Teslim Tarihi:** 12.12.2026 | **Sunum Tarihi:** 17.12.2026  
> **Durum Kuralı:** Gerçekleştirilmemiş hiçbir çıktı tamamlandı (`[x]`) olarak işaretlenmeyecektir.

---

## 1. Sorumluluk Ayrımı Özeti

- **İşveren Ekibi (Eray Selçuk Erna, Tunahan Karabulut):** `01_Requirements/` altındaki işveren gereksinim belgeleri (v0.1, Requirements Review ve onaylı v1.0).
- **Geliştirici ve QA Ekibi (Zeynep Bahar Evcil, Dilara Bebek):** `02_Test_Planning/`, `03_Application/`, `04_Static_Verification/`, `05_Dynamic_Testing/`, `07_Defect_Management/`, `08_Final_Assessment/`, `.github/workflows/`, `README.md` ve `06_Validation/UAT_Report.pdf` içindeki geliştirici yanıt bölümü.
- **Bağımsız Değerlendirici Grup (Ders Sorumlusunca Eşleştirilecek):** `06_Validation/UAT_Report.pdf` içindeki bağımsız kabul testi yürütmesi, bulguları ve değerlendirici onayı.

---

## 2. Dizin Bazlı Zorunlu Teslim Çıktıları

### `01_Requirements/` *(Sorumlu: İşveren Ekibi — Geliştirici Ekip Depoda Arşivler)*
- [ ] `Project_Vision.pdf` — Amaç, kapsam, kapsam dışı, roller, değer, başarı ölçütleri *(v0.1 mevcut, ayrı PDF ve v1.0 bekleniyor)*
- [ ] `SRS_v0.1.pdf` — İlk taslak SRS (değiştirilmeden korunur)
- [ ] `SRS_v1.0.pdf` (veya `SRS.pdf`) — İşveren Requirements Review sonrası onaylı sürüm
- [ ] `User_Stories.pdf` — US-01..US-10 ve Given–When–Then kabul kriterleri (AC-01.1..AC-10.4)
- [ ] `Use_Case_Specs.pdf` — UC-01..UC-05 (aktör, tetikleyici, ön/son koşul, normal/alternatif/istisnai akışlar)
- [ ] `Requirements_Review.pdf` — İşveren ekibi inceleme kontrol listesi (Tablo 16) ve bulgular/karar/düzeltme kanıtı (Tablo 17)
- [ ] *(İsteğe bağlı)* `Wireframes/` — Varsa prototip veya ekran taslakları

### `02_Test_Planning/` *(Sorumlu: Geliştirici ve QA Ekibi — Koddan Önce Commit Edilecek)*
- [x] `Software_Test_Plan.pdf` — Amaç, kapsam/kapsam dışı, test seviyeleri, strateji, araçlar, ortam/sürümler, veri yönetimi, takvim, roller, riskler, giriş/çıkış ve durdurma/yeniden başlama kriterleri, hata yönetimi, teslim çıktıları
- [x] `Risk_Analysis.xlsx` — Risk ID, Olasılık (1–5), Etki (1–5), Risk Skoru, Önlem, Sorumlu
- [ ] `Test_Cases.xlsx` — EP, BVA, Decision Table, State Transition tasarım tabloları + tüm test senaryoları + yürütme kayıtları (v1.0 ve v1.1 ayrı satırlarda!)
- [ ] `Traceability_Matrix.xlsx` — FR-01..FR-17 ve NFR-01..NFR-06 ↔ US/AC ↔ Test ID çift yönlü eşleşme, öncelik, test seviyesi, sürüm, sonuç, Bug ID, retest, kanıt bağlantısı (%100 gereksinim kapsamı)
- [ ] `Test_Data/` — Gerçek kişisel veri içermeyen sentetik test verileri (JSON/CSV/seed tanımları)

### `03_Application/` *(Sorumlu: Geliştirici ve QA Ekibi)*
- [ ] `src/` — Django uygulama kaynak kodu (`config/`, `apps/core/`, `apps/accounts/`, `apps/rooms/`, `apps/appointments/`, `apps/management/`, `templates/`, `static/`)
- [ ] `tests/` — Otomatik test kodları (`unit/` ≥15, `integration/` ≥6, `system/` ≥8, `performance/` Locust)
- [ ] Bağımlılık ve yapılandırma dosyaları (`requirements.txt`, `requirements-dev.txt`, `pyproject.toml`, `.env.example`)
- [ ] Depoda gerçek kişisel veri, parola, token veya API anahtarı bulunmadığının doğrulanması

### `04_Static_Verification/` *(Sorumlu: Geliştirici ve QA Ekibi)*
- [ ] `Code_Review_Report.pdf` — Her iki öğrencinin en az 1 PR incelemesi, GitHub PR bağlantıları, bulgular, geliştirici yanıtları ve kapanış kanıtları
- [ ] `Static_Analysis_Report.pdf` — Ruff, Radon (LOC, Cyclomatic Complexity, Maintainability Index), Bandit (güvenlik) ve kod tekrarı analizi (en az 3 farklı ölçüt, ölçülemeyen varsa gerekçeli); **aynı araç/ayarlarla önce–sonra karşılaştırması** ve ham araç çıktıları

### `05_Dynamic_Testing/` *(Sorumlu: Geliştirici ve QA Ekibi)*
- [ ] `Unit_Test_Report.pdf` — ≥15 otomatik birim testi, test verisi, beklenen/gerçek sonuç, özgün pytest çıktısı
- [ ] `Integration_Test_Report.pdf` — ≥6 entegrasyon testi (modüller arası akış, PostgreSQL, eş zamanlı çakışma, RBAC, cascade iptal), özgün araç çıktısı
- [ ] `System_Test_Report.pdf` — ≥8 Playwright fonksiyonel E2E testi + fonksiyonel olmayan testler:
  - Performans testi: Locust (NFR-01: 20 eş zamanlı kullanıcı, 5 dk, ≥30 oda & ≥1000 rezervasyon, p95 ≤ 2 sn) + özgün HTML/CSV çıktısı
  - Güvenlik testi: Yetkilendirme, RBAC, IDOR, girdi doğrulama, şifre özetleme incelemesi (NFR-02, NFR-03, NFR-06)
  - Kullanılabilirlik testi: 5 katılımcı, 3 görev, tamamlama süresi/hata/geri bildirim (NFR-04, BG-02)
  - Güvenilirlik / kalıcılık testi: Sunucu yeniden başlatma sonrası veri kalıcılığı (NFR-05)
- [ ] `Coverage_Report/` — HTML ve JSON kapsam çıktıları (Statement Coverage ≥ %80, Branch Coverage ≥ %70, yalnızca uygulama kodu, dışlanan dosyaların gerekçesi ve `coverage.py` kapsam türü açıklaması)

### `06_Validation/` *(Sorumlu: Bağımsız Değerlendirici Grup + Geliştirici Yanıtı)*
- [ ] `UAT_Report.pdf` — ≥5 bağımsız kabul senaryosu, değerlendirici grup bilgisi, sürüm (`v1.0`), senaryo/AC ID, Given–When–Then, gerçek sonuç, Pass/Fail, kullanıcı geri bildirimi, kanıt, kabul/koşullu kabul/ret kararı, değerlendirici onayı ve geliştirici ekip yanıtı

### `07_Defect_Management/` *(Sorumlu: Geliştirici ve QA Ekibi)*
- [ ] `Bug_Report.xlsx` — GitHub Issues bağlantılarıyla tüm doğrulanmış hatalar (Bug ID, ilgili FR/TC, başlık, tespit sürümü, ortam, yeniden üretim adımları, beklenen/gerçek sonuç, severity, priority, sorumlu, durum, kanıt, kök neden, düzeltme commit SHA, düzeltilen sürüm, retest sonucu)
- [ ] `Change_Request.pdf` — `v1.0` sonrası en az 1 anlamlı değişiklik talebi (gerekçe, etkilenen gereksinimler/modüller/testler, risk, onay)
- [ ] `Regression_Test_Report.pdf` — Düzeltilen hatanın yeniden testi (**Retest**) ile en az 5 mevcut testin **Regresyon Testi** ayrı gösterilerek önce/sonra sonuçları, yeni hatalar ve kalan riskler

### `08_Final_Assessment/` *(Sorumlu: Geliştirici ve QA Ekibi)*
- [ ] `Quality_Metrics_Report.pdf` — `v1.0` ve `v1.1` karşılaştırmalı ham sayılar ve araç bilgileriyle: Test Pass Rate (+ Pass/Fail/Blocked/Not Run), Requirements Coverage, Defect Density (KLOC), Defect Closure Rate, Statement Coverage, Branch Coverage (payda sıfırsa `N/A`)
- [ ] `VV_Summary_Report.pdf` — Doğrulama vs Geçerleme kanıt eşleştirmesi, hedef–gerçekleşen metrikler, önce/sonra karşılaştırması, açık hatalar ve kalan riskler, kabul kararı, çıkarılan dersler, gelecek iyileştirmeler ve *"yüksek test kapsamının hatasızlık garantisi olmadığı"* tartışması *(Quality Metrics ile tek birleşik PDF de olabilir; ayrı tutulması önerilir)*
- [ ] `Individual_Contributions.pdf` — Zeynep Bahar Evcil ve Dilara Bebek için ayrı görev, doküman, commit/PR/Issue bağlantıları ve test katkıları
- [ ] `AI_Usage_Declaration.pdf` — Kullanılan AI araçları, kullanım amacı, doğrulama yöntemi ve yapılan düzeltmeler

### Kök Dizin ve CI *(Sorumlu: Geliştirici ve QA Ekibi)*
- [ ] `.github/workflows/ci.yml` — Push/PR üzerinde otomatik birim/entegrasyon testleri, statik analiz ve kapsam çıktısı; en az 1 başarılı ve 1 başarısız çalıştırma kanıtı
- [ ] `README.md` — Kurulum, çalıştırma, test komutları, örnek veri hazırlama, araç/sürüm listesi, doküman bağlantıları, üçüncü taraf lisans bilgileri, depo URL'si, `v1.1` etiketi ve commit SHA

---

## 3. Aşama 1 Planlama Belgeleri Durumu (Mevcut Durum — 08.12.2026)

Aşağıdaki Aşama 1 planlama belgeleri çalışma klasöründe oluşturulmuştur (uygulama kodu henüz yazılmamıştır):
- [x] `PROJECT_ANALYSIS.md`
- [x] `REQUIREMENTS_GAP_ANALYSIS.md`
- [x] `TECHNICAL_ARCHITECTURE_PLAN.md`
- [x] `DEVELOPMENT_ROADMAP.md`
- [x] `TEAM_TASK_DISTRIBUTION.md`
- [x] `DELIVERABLE_CHECKLIST.md`
- [x] `AI_USAGE_LOG.md`

## 4. İlk geliştirme ve test tasarımı (09.12.2026)

- İlk test planı ve risk analizi hazır. Test senaryoları ve izlenebilirlik matrisinde 44 planlı senaryo ve 23 gereksinim var. v1.0 ve v1.1 yürütme kayıtları bekliyor.
- Django uygulamasında öğrenci kaydı, giriş, hesap kilidi, oda takvimi, rezervasyon ve iptal akışı çalışır. Yerel SQLite üzerinde 5 başlangıç testi geçti.
- Bu klasör bağımsız bir Git deposu olmadığı için yönergedeki kod öncesi GitHub kaydı ve sürüm kanıtları beklemede.

## 5. Uygulama işlevleri ve yerel doğrulama (09.12.2026)

- Öğrenci oda rezervasyonu ve randevu talebi gönderebilir, geçmişini görüntüleyebilir ve süre koşulu sağlanıyorsa iptal edebilir.
- Akademisyen ofis saati tanımlar, düzenler ve kaldırır. Randevu taleplerini onaylar veya reddeder.
- Yönetici fakülte ve oda kayıtlarını, oda açma ve kapatma işlemlerini, akademisyen hesaplarını ve hesap durumlarını yönetir. Rezervasyonları fakülte ve tarihe göre izleyebilir.
- Yerel SQLite üzerinde 15 Django testi geçti. Şema geçişleri uygulandı. Çalışan sunucuda giriş ve kayıt ekranları HTTP 200 döndürdü.
- Bu çalışma yerel işlev doğrulamasıdır. PostgreSQL eş zamanlılık, Playwright, Locust, kapsam ölçümü ve bağımsız kabul kanıtları bekliyor.

## 6. Rezervasyon iş kuralları ve PostgreSQL test hazırlığı (09.12.2026)

- Oda listesinde fakülte filtresi, takvimde müsait saat seçimi ve rezervasyon formunda alan bazlı iş kuralı mesajları eklendi. Yönetim listesi, bitmiş rezervasyonların durumunu Tamamlandı olarak günceller.
- SQLite koşusunda 24 test geçti. PostgreSQL gerektiren 1 eş zamanlılık testi atlandı. PostgreSQL 16 servisini kullanan GitHub Actions iş akışı hazır. GitHub çalıştırma kanıtı bekliyor.

## 7. Teknik teslim kanıtları (10.12.2026)

- İşveren v0.1 belgesinden vizyon, SRS, kullanıcı hikâyeleri, kullanım senaryoları ve inceleme bölümleri ayrı PDF olarak arşivlendi. Onaylı SRS v1.0 ve konu onay kaydı bekliyor.
- 18 birim ve 8 tarayıcı testi geçti. Son yerel koşuda 44 test geçti, 1 PostgreSQL testi atlandı. Ayrı PostgreSQL CI koşusunda eş zamanlılık doğrulandı.
- v1.1 ile 22/23 gereksinim için en az bir yürütme kanıtı var. NFR-04 için beş katılımcı ve üç görev bekliyor.
- Beş dakikalık PostgreSQL yük testinde 30 oda ve 1.000 başlangıç rezervasyonu, 20 kullanıcı, 9.254 istek ve sıfır hata ölçüldü. Oda takvimi p95 110 ms ve rezervasyon p95 370 ms.
- BUG-01 GitHub Issue üzerinden kaydedildi, önce başarısız koşuyla yeniden üretildi, sonra düzeltildi ve yeniden testten geçti. Regresyon ve kalite metrikleri raporları hazır.
- İki gerçek ekip PR incelemesi, bireysel katkı onayları, işveren değişiklik onayı, beş bağımsız UAT senaryosu ve ders sorumlusu erişimi bekliyor. UAT raporu yürütme formu olarak hazır.

## 8. Güncel teslim denetimi — 10 Aralık 2026 iyileştirmesi

Yukarıdaki tarihli bölümler geçmiş kayıttır. Güncel teknik kanıt `f1cec70` ve [son değerlendirme](08_Final_Assessment/IMPROVEMENT_ASSESSMENT.md) üzerinden değerlendirilir. Dosyanın var olması, insan onayı veya kabulün tamamlanması anlamına gelmez.

- [x] Kaynak DOCX ve `01_Requirements/` özgün sürümleri korundu; FR/NFR/BR/US/36 AC/UC/BG/E için 93 ayrı kimlik eşlendi.
- [ ] Onaylı SRS v1.0 ve işveren Requirements Review kararları teslim alınmadı.
- [x] STP, risk analizi, EP/BVA/karar tablosu/durum tasarımı mevcut; yeni koşular Test_Cases/RTM'ye ayrı sayfalarda eklendi.
- [ ] Kod geliştirmeden önceki GitHub plan kaydı kanıtlanamıyor; geçmiş değiştirilmedi.
- [x] Django uygulaması, veri kısıtları, güvenlik, yönetim ve Türkçe ekranlar geliştirildi; 127 PostgreSQL testi geçti.
- [x] 18 birim, 99 normal entegrasyon, 10 eş zamanlılık testi; Chrome/Firefox'ta 15'er gerçek sistem testi geçti.
- [x] Yük testi tam süreyle yapıldı: 30 oda/1000 başlangıç rezervasyonu/20 kullanıcı; 309,82 saniye; 10.878 istek/0 hata.
- [x] Sunucu yeniden başlatılarak kalıcılık; CSRF/rol/sahiplik/XSS/hash/negatif girdiler doğrulandı.
- [x] %96,34 yürütülebilir satır ve %87,32 dal; HTML/JSON ham kanıtı ve kapsam sınırlamaları mevcut.
- [x] Ruff, Radon, Bandit aynı kapsamda önce/sonra; artan CC/azalan MI ve ölçülmeyen kod tekrarı açıkça raporlandı.
- [ ] İki öğrencinin karşılıklı gerçek Pull Request incelemeleri bekliyor.
- [x] BUG-02–BUG-07 teknik düzeltme ve retestleri yerel hata kaydında mevcut; özgün BUG-01 kaydı korundu.
- [ ] Yeni yerel bulgular için GitHub Issue bağlantıları oluşturulmadı; bağımsız insan kapanışı bekliyor.
- [x] Retest ve mevcut yedi akışın regresyonu ayrı raporlandı; kapsam değiştirmeyen CR-02 kaydı mevcut.
- [x] Kullanılabilirlik için beş katılımcılı üç görev planı ve 15 boş görev satırı hazırlandı.
- [ ] NFR-04/BG-02 gerçek katılımcı ölçümü ve beş bağımsız UAT senaryosu yürütülmedi.
- [x] Güncel PDF/XLSX raporlar, eski özgün arşivler, AI beyanı, README ve gerçek ortam kaydı mevcut.
- [ ] İnsan bireysel katkı beyanları, işveren onayları ve nihai kabul kararı bekliyor.
- [x] Yeni CI hesap/kapsam/iki tarayıcı kontrollerini içeriyor.
- [ ] Yeni branch için uzak CI çalıştırılmadı; push/merge yapılmadı; ders sorumlusu erişimi bu oturumda doğrulanmadı.

Bu oturumda teknik çalışma tamamlandı; tüm ders teslimlerinin insan bağımlılıkları nedeniyle yüzde yüz tamamlandığı iddia edilmez. Mevcut teknik v1.0/v1.1 etiketleri değiştirilmedi.

## 9. Kontrollü entegrasyon eki — 10 Aralık 2026

Önceki bölüm sonuçları kendi revizyonlarının tarihli kayıtlarıdır. Entegrasyonun güncel teslim karşılıkları [inceleme](08_Final_Assessment/INTEGRATION_REVIEW.md), [test raporu](05_Dynamic_Testing/INTEGRATION_TEST_REPORT.md), [RTM eki](02_Test_Planning/Integration_Traceability.json) ve [yeni kanıtlardır](05_Dynamic_Testing/Evidence/Integration/).

- [x] Yerel yedek; dört commit, main, güvenlik/servis/veri kısıtları, CI ve 142 mevcut test adı korundu.
- [x] Ortak değişen 26 dosyanın ayrı karar kaydı; kaynak arayüz, üç rolün Hesabım/profil/şifre değiştirmesi entegre edildi.
- [x] Temiz kurulum ve üç eski şema geçişi, veri koruma ve geçersiz eski e-posta çakışması SQLite/PostgreSQL'de doğrulandı.
- [x] Kota/doluluk ayrımı ve tam başlangıç/bitiş sınırları; 11 PostgreSQL yarışı, yetki ve güvenlik regresyonu geçti.
- [x] 158 senaryo: PostgreSQL 155 Pass/3 kapsam Skip, SQLite 144 Pass/14 Skip. Chrome/Firefox 17'şer Pass.
- [x] 30 oda/1000 başlangıç rezervasyonu/20 kullanıcı, 309,81 saniye, 9.963 istek/0 hata; p95 sınırları sağlandı. Kalıcılık, kapsam eşiği ve statik kontroller geçti.
- [x] E-posta doğrulama/reset alınmadı; panelden süper kullanıcı açma kapalı, bu özelliklerin 3 testi gerekçeli Skip olarak korundu.
- [ ] Onaylı v1.0, işveren kararları, panelden ek yönetici kapsam kararı, gerçek NFR-04/BG-02, bağımsız UAT ve insan PR incelemeleri bekler.
- [ ] Push/uzak CI yapılmadı. Boş [insan yürütme formu](06_Validation/DEGERLENDIRME_KAYDI.md) kaynak daldan alındı; sonuç doldurulmadı.

## 10. Aşama 3 — CR-03 ve kullanılabilirlik geliştirmesi

- [x] 7744b76 yerel yedeği; dört Dilara ve üç entegrasyon commiti, main ve eski etiketler korundu.
- [x] Bildirilen e-posta onayı CR-03; ayrı SRS/UC/US/AC revizyonu ve gerçek onay kanıtı için boş alan.
- [x] Güvenli doğrulama, geçiş, kendi oturumuyla sınırlı yeniden gönderim, özel yerel posta; şifre sıfırlama/genel bildirim yok.
- [x] ISUBÜ tipografik kimlik, resmî kaynak araştırması, gerçek oda/akademisyen araması, özetler, filtreler ve yönetim sayaçları.
- [x] PostgreSQL 180 Pass/3 Skip; SQLite 167 Pass/16 Skip; iki tarayıcıda 18'er Pass; dört ekran genişliği.
- [x] 30 oda/1000 rezervasyon/20 kullanıcı, 309,63 saniye/9012 istek/0 hata; p95 oluşturma 930 ms. Kalıcılık, satır/dal eşikleri ve statik kontroller geçti.
- [x] Üç güncel PDF eki ve dört XLSX'te Aşama 3 CR03 sayfası; eski dosyalar/hücreler/arşivler korundu. 112 kimlik RTM ile bağlı.
- [ ] Gerçek SMTP/HTTPS teslimi, gerçek onay belgesi/SRS v1.0, bağımsız UAT, beş katılımcı ve insan PR/katkı beyanları bekler. KALAN_INSAN_GOREVLERI.md adımları geçerlidir.
- [ ] Ayrı statement ölçümü yapılmadı; coverage.py yürütülebilir satır ve dal sonuçları açık adlarıyla raporlanır. Uzak CI/push yapılmadı.

## 11 Aralık 2026 final denetimi

Denetim, yönergenin 9. bölümündeki **100 puanlık** dağılımı kullanır. Ağırlıklar ders yönergesine aittir. Ders notu tahmini yapılmadı. Teknik kanıtlar test edilen commit’e bağlıdır.

| Ölçüt | Ağırlık | Kanıt ve açık iş |
|---|---:|---|
| Proje vizyonu ve SRS | 10 | Vizyon ve SRS v0.1 arşivde. CR-03 eki hazır. İmzalı veya yazılı işveren v1.0 onayı bekliyor. |
| Kullanıcı hikâyeleri, kabul kriterleri ve kullanım senaryoları | 8 | User_Stories.pdf ve Use_Case_Specs.pdf arşivde. |
| Gereksinim incelemesi | 5 | İnceleme ve boşluk kayıtları var. İşverenin tarihli karar ve kapanış kanıtı bekliyor. |
| Test planı ve risk analizi | 7 | Software_Test_Plan.pdf ve Risk_Analysis.xlsx var. Kod öncesi GitHub commit’i kanıtlanamadı. |
| Test tasarımı ve senaryolar | 10 | Test_Cases.xlsx, sınır değerleri, karar tablosu, durum geçişi, eşdeğer bölümlendirme ve yürütme kayıtları var. |
| İzlenebilirlik | 5 | Traceability_Matrix.xlsx ve Stage3_Traceability.json var. NFR-04 gerçek katılımcı sonucunu bekliyor. |
| Çalışan uygulama ve teknik yapı | 5 | Django ve PostgreSQL CI, yerel deneme, migration ve sentetik veri komutları var. Canlı ders sunumu bekliyor. |
| Statik analiz ve kod incelemesi | 10 | Önce–sonra statik ölçümler ve iki PR inceleme bağlantısı var. Dilara’nın son düzeltmeleri yeniden incelemesi ve öğrencilerin inceleme beyanı bekliyor. |
| Birim ve entegrasyon | 8 | Birim ve entegrasyon raporları ile güncel PostgreSQL CI var. |
| Sistem ve fonksiyonel olmayan testler | 7 | Chromium, Firefox, kalıcılık, yetkilendirme ve yük kanıtları var. Beş gerçek katılımcı ve gerçek SMTP teslimi bekliyor. |
| Bağımsız kabul | 5 | Beş senaryo ve CR-03 ek senaryosu için form hazır. Eşleştirilen grubun yürütmesi ve kararı bekliyor. |
| Hata yönetimi ve regresyon | 5 | BUG-01, önce/sonra, Issue bağlantısı, regresyon raporu ve CR-03 ekleri var. |
| Otomasyon ve CI | 5 | Başarılı ve başarısız CI kayıtları ve kapsam çıktıları var. |
| Kalite metrikleri ve sonuç | 5 | Önce/sonra metrik raporu ve güncel CI bağlantıları var. İnsan ölçümleri gerçek sonuç geldiğinde eklenir. |
| Bireysel katkı ve sunum | 5 | GitHub katkı ve inceleme bağlantıları var. Öğrencilerin kendi katkı beyanı ve 17 Aralık canlı sunumu bekliyor. |
| **Toplam yönerge ağırlığı** | **100** | **Kalan kabul ve onay kayıtları aşağıda.** |

### İnceleme bulgularının teknik durumu

- [Dilara’nın PR #2 incelemesi](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/pull/2#pullrequestreview-6288712346) gerçek GitHub incelemesidir. İlgili geliştirmeler PR #3’e seçici olarak taşındı. PR #2 bütünüyle birleştirilmedi.
- Tam yetkili yönetici hesabı panel formundan oluşturulamıyor. Bir test, süper kullanıcı tarafından gönderildiğinde bile bu isteğin reddedildiğini doğruluyor. Yönetici kurulumu komut satırında kontrollü yapılıyor.
- Akademisyen hesabı düzenlenirken fakülte boş bırakılamıyor. Yetkisi devredilmiş yöneticiler yüksek yetkili hesapları düzenleme listesinde göremiyor. Son düzeltmelerin entegrasyon testleri var.
- E-posta doğrulaması başarısız giriş sayacını ve mevcut kilidi koruyor. Doğrulama sırasında yeni parola belirleniyor ve önceki parola geçersiz kalıyor.
- [PR #3 değişiklik talebi](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/pull/3#pullrequestreview-6294809218) ve [son onay](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/pull/3#pullrequestreview-6294971303) kayıtlı. Düzeltme `cc48002`, kontrollü merge `cc23887`. Bu oturumda Zeynep hesabından gönderilen inceleme AI desteklidir.

### En güncel doğrulanmış main kanıtı

[cc23887 CI koşusunda](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/actions/runs/48739936540) 194 Django senaryosunun 191’i geçti, 3’ü atlandı. Chromium ve Firefox ayrı ayrı 20 testten geçti. [Başarısız CI kanıtı](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/actions/runs/48520947773) BUG-01’in düzeltme öncesi koşusudur.

### Classroom öncesi gereken gerçek kayıtlar

1. Dilara, fakülte ve yönetici izinleri düzeltmelerini test edip PR’a kendi inceleme sonucunu ekler. Öğrenciler gerçek bireysel katkı beyanlarını doldurur.
2. Ders sorumlusunun belirlediği bağımsız grup UAT sonucunu ve kabul kararını yazar. Beş katılımcı için üç görev ayrı ayrı ölçülür. [Yürütme formu](06_Validation/DEGERLENDIRME_KAYDI.md).
3. İşveren, v1.0 ve CR-03 kararını tarihli mesaj veya imzayla onaylar. Gerçek e-posta teslimi için yetkili SMTP ortamı gerekir.
4. Ders sorumlusunun GitHub hesabı öğrenilir ve özel depoya erişimi doğrulanır. Mevcut sürüm etiketi ve gönderilecek SHA aynı commit’i göstermelidir. [v1.1 teknik etiketi](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/tree/v1.1) eski sürümü işaret eder. Classroom’da gönderim yapılmadı.


### Ölçüm ekleri

[cc23887 yük koşusu](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/actions/runs/48754742569) 20 kullanıcı, 309,87 saniye, 30 oda ve 1.000 tarihsel rezervasyonla 7.358 istek işledi. Hata sayısı sıfır. Oda takvimi p95 240 ms, rezervasyon oluşturma p95 1.200 ms. Her ikisi için 2 saniyelik hedef karşılandı.

Aynı main commit’inde yürütülebilir satır kapsamı 1.112/1.175 (%94,64), dal kapsamı 222/266 (%83,46). Yürütülebilir satır oranı Coverage.py sayımıdır. [Ham sonuçlar](05_Dynamic_Testing/Evidence/Final-main-cc23887/).

PR #4 düzeltmelerinde 29 hedefli yerel test ve [PostgreSQL, Chromium ve Firefox kontrolleri](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/actions/runs/48755356955) geçti. PR yeniden incelemeye açık.
