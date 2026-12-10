# YAPAY ZEKÂ KULLANIM GÜNLÜĞÜ (AI USAGE LOG)

> **Proje:** Fakülte Çalışma Odası ve Akademisyen Randevu Sistemi  
> **Amaç:** Yazılım Doğrulama ve Geçerleme dersi Final Projesi Yönergesi Bölüm 8.1 uyarınca, proje süresince kullanılan yapay zekâ araçlarının, kullanım amaçlarının, üretilen çıktıların ekip tarafından nasıl doğrulandığının ve yapılan düzeltmelerin şeffaf biçimde kayıt altına alınması.  
> **Final Dönüşümü:** Bu günlük Aşama 11'de `08_Final_Assessment/AI_Usage_Declaration.pdf` belgesinin resmi kaynağı olarak kullanılacaktır.

---

## 1. Kullanım İlkeleri ve Akademik Dürüstlük Taahhüdü

1. Yapay zekâ araçları analiz, planlama, doküman taslağı oluşturma, kod/test yazım desteği ve hata ayıklama amacıyla yardımcı araç olarak kullanılmaktadır.
2. Yapay zekâ tarafından üretilen **hiçbir test sonucu, kapsam yüzdesi, hata kaydı, kullanıcı geri bildirimi veya bağımsız UAT çıktısı** uydurulmayacak; tüm test ve analiz sonuçları gerçek araç çalıştırmalarından elde edilecektir.
3. İşveren ekibinin sorumluluğundaki `v1.0` gereksinim onayı veya `Requirements Review` sonuçları yapay zekâ ile uydurulmayacaktır.
4. Üretilen tüm belgeler, mimari kararlar, kaynak kodlar ve testler ekip üyeleri (Zeynep Bahar Evcil ve Dilara Bebek) tarafından tek tek incelenecek, doğrulanacak ve sunumda (17.12.2026) bizzat açıklanabilecek düzeyde sahiplenilecektir.

---

## 2. Kronolojik Kullanım Kayıtları

| Kayıt ID | Tarih | Aşama | Kullanılan Araç | Kullanım Amacı | Üretilen Çıktılar | Ekip Doğrulaması ve Düzeltmeler | Sorumlu |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **AI-01** | 08.12.2026 | Aşama 1 | Antigravity (Google DeepMind) | Yönerge PDF'i (`VV FinalProjesi Yonerge (4).pdf`) ve İşveren Gereksinim Belgesi v0.1 (`Fakülte Çalışma Odası ve Akademisyen Randevu Sistem Gereksinimleri.docx`) üzerinde kapsamlı gereksinim analizi, boşluk/tutarsızlık tespiti, teknik mimari ve 11 aşamalı V&V planlaması taslaklarının oluşturulması | `PROJECT_ANALYSIS.md`, `REQUIREMENTS_GAP_ANALYSIS.md`, `TECHNICAL_ARCHITECTURE_PLAN.md`, `DEVELOPMENT_ROADMAP.md`, `TEAM_TASK_DISTRIBUTION.md`, `DELIVERABLE_CHECKLIST.md`, `AI_USAGE_LOG.md` | *Bekliyor:* Zeynep Bahar Evcil ve Dilara Bebek tarafından kaynak PDF/DOCX ile satır satır karşılaştırılacak, işveren ekibine iletilecek GAP soruları onaylanacak ve gerekli ekip düzeltmeleri bu sütuna işlenecektir. | Zeynep Bahar Evcil, Dilara Bebek |
| **AI-02** | 09–10.12.2026 | Test planlama ve uygulama | OpenAI Codex | Django uygulaması, test planı, test senaryoları, izlenebilirlik matrisi ve otomatik testlerin hazırlanması | Uygulama kaynak kodu, başlangıç raporları ve GitHub Actions yapılandırması | Codex yerel Django testlerini çalıştırdı. Ekip incelemesi ve bağımsız kabul bekliyor. | Geliştirici ve QA ekibi |
| **AI-03** | 09.12.2026 | Arayüz | OpenAI Codex ve ImageGen | Giriş ve kayıt düzeninin yenilenmesi, kütüphane görseli oluşturulması | Django şablonları, ortak CSS ve kampüs görseli | Codex giriş ve kayıt ekranlarını 1440 ve 390 pikselde tarayıcıda kontrol etti. | Geliştirici ve QA ekibi |

---

## 3. Sonraki Aşamalarda Kayıt Kuralları

Aşama 2'den Aşama 11'e kadar her yapay zekâ desteğinde yukarıdaki tabloya yeni satır (`AI-02`, `AI-03`, ...) eklenecek; özellikle:
- Hangi dosya/modül/test için destek alındığı,
- AI çıktısında tespit edilen hatalar veya eksikler,
- Ekibin yaptığı manuel doğrulama ve düzeltmeler
açıkça belirtilecektir.

- **AI-04 (10.12.2026, OpenAI Codex)** — Final yönergesine göre kanıt paketini oluşturdu. Birim, entegrasyon, tarayıcı, kalıcılık, statik analiz ve yük çıktıları gerçek araçlardan alındı. BUG-01 önce başarısız sonra başarılı testle doğrulandı. İşveren onayı, bireysel katkı ve bağımsız kabul kayıtları henüz ekip tarafından tamamlanmadı.

- **AI-05 (10.12.2026, OpenAI Codex, Dilara'nın çalışma oturumu)** — `5927b26` başlangıcında kaynaklar, DOCX, PDF/XLSX teslimleri ve Git geçmişi incelendi. Temiz çalışma alanından `dilara/proje-iyilestirme` branch'i oluşturuldu; mevcut yerel Git kimliği değiştirilmedi. SQLite başlangıcı 44 Pass/1 Skip, izole PostgreSQL başlangıcı 45 Pass. Yeni servis ve güvenlik testlerinin düzeltme öncesi başarısızlıkları `Evidence/Improvement/retest-before.txt` içinde korundu. Konu/rol denetimleri, DB kısıtları, Türkçe CSRF hatası, yönetici rolü ve oda kapatma onayı geliştirildi. Python 3.12'nin yerel kütüphane sorunu nedeniyle testlerde Python 3.14 kullanıldı. Kod, test ve belge değişiklikleri AI desteklidir; insan incelemesi ve işveren onayı anlamına gelmez. Bu oturumda push/merge yapılmadı. Sonraki yürütmeler ve kalan engeller ek kanıtlarla kaydedilecektir.

- **AI-06 (10.12.2026, OpenAI Codex)** — E-01–E-07 ekranları gerçek Chrome for Testing 159.0.8154.6 ve Firefox 159.0 ile 1366×768/390×768 boyutlarında incelendi. Her tarayıcıda 15 test geçti. Tarih alanlarının yinelenen kimlikleri düzeltildi; Türkçe özet, konu sayacı, bekleme durumu, iptal açıklamaları, atlama bağlantısı ve yönetim görünümü iyileştirildi. Görsel incelemede bulunan ofis saati başlığı çakışması giderildi. Ek yönetim testiyle bulunan yinelenen oda adı HTTP 500 hatası alan doğrulaması ve transaction kilidiyle düzeltildi; önce/sonra kanıtı korundu. Ekip üyesi incelemesi veya gerçek kullanıcı kabulü yapılmış sayılmadı.

- **AI-07 (10.12.2026, OpenAI Codex)** — İşveren belgesindeki 36 AC ayrı testlerle ve toplam 93 kimlik gerçek yürütmelere bağlandı. Son PostgreSQL 18.6 koşusu 127 Pass; SQLite 117 Pass/10 PostgreSQL Skip; bağımsız birim sayısı 18, transaction yarışı 10. Coverage.py: 736/764 yürütülebilir satır ve 124/142 dal. İki gerçek sunucu süreciyle kalıcılık geçti. İzole yük koşusunda 30 oda/1000 rezervasyon/20 kullanıcı ve hazır kullanıcılar sonrası 309,82 saniyede 10.878 istek, 0 hata; takvim p95 89 ms, oluşturma p95 230 ms. İlk 297,6 saniyelik koşu başarılı sayılmadı ve kanıtı korundu. Sentetik parola uyarılarıyla üretim kodu güvenlik taraması ayrıldı; üretim Bandit bulgusu 0. Uzak CI çalıştırılmadı, yeni Issue veya insan onayı oluşturulmadı.

- **AI-08 (10.12.2026, OpenAI Codex)** — Teslim XLSX dosyalarına yeni güncel sayfalar eklendi; eski hücre/formüller ve Archive/v1.1 kopyalarının 5927b26 ile birebir aynı olduğu denetlendi. Güncel test/statik/regresyon/değişiklik/kalite/V&V/AI/bireysel katkı PDF'leri ve beş katılımcılı kullanılabilirlik planı render edilip incelendi; sayfa sonunda yalnız kalan başlıklar ve bölünen yük tablosu düzeltildi. Bireysel katkı raporu gerçek yerel Git kayıtlarını AI katkısından ayırır; insan beyanı/onayı hâlâ bekler. Gereksinim kaynakları değişmedi. README, teslim listesi ve son değerlendirme gerçek sonuçlarla güncellendi. Bilinen anahtar/token imzaları tarandı; bulgu yoktur, taramanın kapsam sınırı kaydedildi. AI raporları ekip ve işveren kabulü yerine geçmez.

- **AI-09 (10.12.2026, kaynak Zeynep dalının kaydı)** — `987ea96:AI_USAGE_LOG.md` içindeki farklı AI-05 kaydı kaybedilmeden burada kaynaklandırıldı: OpenAI Codex ile rol seçimi, SRS uyumlu kayıt, oda kapatma onayı, Hesabım/şifre yönetimi ve üç rolün arayüzleri geliştirilmiş; yerel Django/Playwright kontrolleri bildirilmiş, ekip PR incelemesi bekliyor. Bu kaynak beyanı bu oturumda insan incelemesi yapıldığı anlamına gelmez.

- **AI-10 (10.12.2026, OpenAI Codex, kontrollü entegrasyon)** — `e1f79a5` yerel yedeği alındı; `987ea96` kaynağıyla ortak değişen 26 dosya ayrı değerlendirildi. Hesabım ve kaynak arayüz mevcut güvenlik/servis/migration/testlerle birleştirildi. Accounts dallanması veri silmeden merge migration'ıyla bağlandı; eski e-posta metaverisi pasif korundu. E-posta doğrulama/reset ve panelden süper kullanıcı oluşturma etkinleştirilmedi. Kota Tablo 5/BR-06 ile fiziksel doluluktan ayrıldı. İlk şifre formu uyarlamasındaki Django API hatası ve migration test fixture'ının kardeş yaprak durumu düzeltildi; başarısız ilk koşular saklandı. Son PostgreSQL 155 Pass/3 kapsam Skip; SQLite 144 Pass/14 Skip; Chrome/Firefox 17'şer Pass; 808/839 satır ve 140/160 dal. Yeni 309,81 saniyelik yükte 9.963 istek/0 hata ölçüldü. İki süreçle kalıcılık doğrulandı. Test/inceleme/RTM ekleri AI destekli hazırlandı; insan onayı, kullanıcı ölçümü, uzak CI veya başka ekip üyesinin manuel katkısı uydurulmadı. Mevcut kimlikle açıklayıcı yerel commitler; push/main müdahalesi yok.

- **AI-11 (10.12.2026, OpenAI Codex, Aşama 3)** — Kullanıcının bildirdiği işveren e-posta doğrulama onayı CR-03 olarak kayıtlandı; gerçek imza/mesaj kanıtı üretilmedi. Resmî ISUBÜ sayfalarından öğrenci uzantısı/kurumsal materyal araştırıldı; logo izni doğrulanamadığından tipografik kimlik ve projeye ait favicon kullanıldı. Token/nonce, süre, tüketim ve yeniden gönderim kilitleri, kendi oturumuyla sınırlı posta, eski bayrak geçişi ve özel yerel posta kutusu eklendi. Üç rolün gerçek özet/arama/filtre/saat etkileşimleri geliştirildi. İlk no-referrer kaynaklı CSRF sorunu, test seçicisi belirsizlikleri ve bekleme bağlamındaki NameError düzeltildi; başarısız ilk kanıtlar saklandı. PostgreSQL 180 Pass/3 kapsam Skip, SQLite 167 Pass/16 Skip; Chrome ve Firefox 18'er Pass. Yeni yük 309,63 saniye/9012 istek/0 hata. Satır 1023/1078, dal 203/244; satır ölçümü ayrı statement sayımı diye sunulmadı. PDF/Spreadsheets becerileriyle üç PDF eki, dört XLSX sayfası, RTM/risk/hata/AI/README belgeleri üretildi ve render edildi; eski hücre/formüller ve arşivler karşılaştırıldı. Sentetik demo, özel geçici SQLite ve posta klasöründe hazırlandı; parola/token Git'e konmadı. Gerçek SMTP teslimi, insan PR incelemesi, işveren imzası, UAT ve beş katılımcılı ölçüm yapılmadı; push/main/etiket müdahalesi yok.

Aşama 3 son güvenlik eki: öğrenci doğrulama durumu oturum hash’ine bağlandı; ön doğrulama oturumunun onaydan sonra yeni giriş olmadan erişim kazanması önlendi. Kilit atlatma regresyonu eklendi; eski genel oturum/rol kuralları ve parola değişiminde mevcut oturum koruması devam eder. Son kaynak için yük ölçümü ayrıca tekrarlandı; gerçek özet kanıtı Performance-Session altında tutulur.

Son ölçüm: yeni oturum hash’iyle 309,65 saniye / 10.268 istek / 0 hata; takvim p95 120 ms, oluşturma p95 350 ms, toplam p95 290 ms. Son kaynak kapsamı 1023/1078 yürütülebilir satır ve 203/244 dal. Takvim hata sonrası yeniden okuma düzeltmesi ve altı deterministik keşif regresyonu 2f78360 içinde kaydedildi.

Son salt okunur yönetim etiketi Türkçeleştirildi; dokuz mevcut hesap güvenlik testi ve gerçek yerel yönetim ekranı yeniden kontrol edildi. Son kapsam 1025/1081 satır (%94,82), 203/244 dal (%83,20). Bu ek koşu ayrı test sayısı gibi toplanmadı. Yanlış ortamla çalıştırılan ek kapsam komutundaki SECRET_KEY hatası ve doğru ortamla geçen tekrar kanıtta korundu.


- **AI-12 (10.12.2026, OpenAI Codex, Aşama 3.1)** — Kullanıcının reddettiği görsel sürüm `backup/asama31-oncesi-20261210` ile yerel yedeklendi. Mevcut Django şablonları üzerinde tek ürün paleti, ortak üç rol iskeleti, açık tema, responsive formlar/takvim/hesap ekranları ve yönetici adaptörü geliştirildi. Üç eski CSS kaldırıldı; yeni bağımlılık veya iş özelliği eklenmedi. Görüntüler gerçekten açılarak incelendi; Django renk önceliği, okunmayan breadcrumb ve Firefox mobil alan kesilmesi giderildi. Teknik grup URL'lerine süper kullanıcı sınırı ve testi eklendi. PostgreSQL 181 başarılı/3 atlanan (eski 180 korunur), Chrome ve Firefox açık/koyu OS tercihinde 19'ar başarılı; son görsel değişiklikler hedefli testlerle kontrol edildi. İlk Playwright önizleme callback hatası ve yanlış test URL'si düzeltildi; kayıtlar saklandı. Ekranlar sentetik veri kullanır. 500/CSRF görsellerinin kontrollü şablon önizlemesi olduğu raporda belirtilir; gerçek posta, insan kabulü, katılımcılı test veya başka ekip üyesi katkısı iddia edilmez. UI_VISUAL_REVIEW.md ve kanıt bağlantıları AI destekli hazırlandı. Yerel uygulama manuel inceleme için açık tutulur; push/merge yapılmaz.
