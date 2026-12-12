# YAPAY ZEKÂ KULLANIM GÜNLÜĞÜ (AI USAGE LOG)

> **Proje:** Fakülte Çalışma Odası ve Akademisyen Randevu Sistemi  
> **Amaç:** Yazılım Doğrulama ve Geçerleme dersi Final Projesi Yönergesi Bölüm 8.1 uyarınca, proje süresince kullanılan yapay zekâ araçlarının, kullanım amaçlarının, üretilen çıktıların ekip tarafından nasıl doğrulandığının ve yapılan düzeltmelerin şeffaf biçimde kayıt altına alınması.  
> **Final Dönüşümü:** Bu günlük Aşama 11'de `08_Final_Assessment/AI_Usage_Declaration.pdf` belgesinin resmi kaynağı olarak kullanılacaktır.

---

## 1. Kullanım İlkeleri ve Akademik Dürüstlük Taahhüdü

1. Yapay zekâ araçları analiz, planlama, doküman taslağı oluşturma, kod/test yazım desteği ve hata ayıklama amacıyla yardımcı araç olarak kullanılmaktadır.
2. Yapay zekâ tarafından üretilen **hiçbir test sonucu, kapsam yüzdesi, hata kaydı, kullanıcı geri bildirimi veya bağımsız UAT çıktısı** uydurulmayacak; tüm test ve analiz sonuçları gerçek araç çalıştırmalarından elde edilecektir.
3. İşveren ekibinin sorumluluğundaki `v1.0` gereksinim onayı veya `Requirements Review` sonuçları yapay zekâ ile uydurulmayacaktır.
4. Üretilen tüm belgeler, mimari kararlar, kaynak kodlar ve testler ekip üyeleri ([anonim] ve [anonim]) tarafından tek tek incelenecek, doğrulanacak ve sunumda (17.12.2026) bizzat açıklanabilecek düzeyde sahiplenilecektir.

---

## 2. Kronolojik Kullanım Kayıtları

| Kayıt ID | Tarih | Aşama | Kullanılan Araç | Kullanım Amacı | Üretilen Çıktılar | Ekip Doğrulaması ve Düzeltmeler | Sorumlu |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **AI-01** | 08.12.2026 | Aşama 1 | Antigravity (Google DeepMind) | Yönerge PDF'i (`VV FinalProjesi Yonerge (4).pdf`) ve İşveren Gereksinim Belgesi v0.1 (`Fakülte Çalışma Odası ve Akademisyen Randevu Sistem Gereksinimleri.docx`) üzerinde kapsamlı gereksinim analizi, boşluk/tutarsızlık tespiti, teknik mimari ve 11 aşamalı V&V planlaması taslaklarının oluşturulması | `PROJECT_ANALYSIS.md`, `REQUIREMENTS_GAP_ANALYSIS.md`, `TECHNICAL_ARCHITECTURE_PLAN.md`, `DEVELOPMENT_ROADMAP.md`, `TEAM_TASK_DISTRIBUTION.md`, `DELIVERABLE_CHECKLIST.md`, `AI_USAGE_LOG.md` | *Bekliyor:* [anonim] ve [anonim] tarafından kaynak PDF/DOCX ile satır satır karşılaştırılacak, işveren ekibine iletilecek GAP soruları onaylanacak ve gerekli ekip düzeltmeleri bu sütuna işlenecektir. | [anonim], [anonim] |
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

- **AI-13 (10.12.2026, OpenAI Codex, Aşama 3.2)** — Resmî kaynaktan üç fakülte adı doğrulandı; doğal kurgusal kişiler/odalar için izole, tekrar çalıştırılabilir sunum komutu ve üç güvenlik testi geliştirildi. Otomatik fixture'lar ve gerçek veriler değiştirilmedi. Ortak kimlik, kısa metinler, kart/istatistik hiyerarşisi ve yönetici düğmeleri düzenlendi. İlişki sorgusu ve adsız hesap bağlantısı seçici çakışması düzeltildi; gerçek test sonuçları UI_VISUAL_REVIEW.md içinde açıklandı. Gerçek tarayıcı görüntüleri açılarak incelendi. İnsan katkısı/onayı veya gerçek kişisel veri iddia edilmedi. Backend iş kuralları, e-posta doğrulaması ve eski test kanıtları korundu; push/merge yapılmadı.

- **AI-14 (10.12.2026, OpenAI Codex, Aşama 3.3)** — Mevcut sürüm yerel yedeklendi. Ortak avatar ve menü kimliği, aynı akademisyen görünümünde ayrı sunum bölümleri, yönetici ad-soyad sütunları ve filtre kartları geliştirildi. Django seçim etiketlerinde kalan teknik kullanıcı adını da gidermek için yalnız `User.__str__` sunum metni değiştirildi; şema/iş kuralları/kimlik doğrulama değişmedi. Yeni fixture e-posta çakışması ve seçim etiketi bulguları giderildi, başarısız kayıtlar korundu. Eski otomatik senaryolar yeni menü adımlarıyla korundu; yeni iki sunum testi eklendi. Gerçek tarayıcı ekranları kaydedilip açılarak incelendi. Sonuçlar UI_VISUAL_REVIEW.md içinde; insan onayı veya katkısı uydurulmadı. Push/merge yapılmadı.

- **AI-15 (10.12.2026, OpenAI Codex, ortak yönetim filtreleri)** — Kullanıcının alt filtre kartlarını reddetmesi üzerine bütün işlevsel yönetim listeleri için üstte tek GET formu geliştirildi. Django ChangeList ve yetkilendirme korundu; rezervasyonda isim/oda araması, kapsayıcı tarih aralığı, durum etiketi, Detay ve doğal sayım sunuldu. Boş alanların lookup olarak kalması testte yakalanıp giderildi. Kaynak metaclass sözlüğü kopyalanarak düzeltildi; testler gevşetilmedi. Hedefli testler ve Chrome/Firefox etkileşimleri çalıştırıldı, gerçek ekranlar açılıp incelendi. İlk başarısız test/görsel koşular ve önceki kanıtlar korundu. Servis, migration veya gerçek veri değişmedi; push/merge yapılmadı. Sonuçlar UI_VISUAL_REVIEW.md içinde.

- **AI-16 (10.12.2026, OpenAI Codex, PR #3 CI onarımı)** — Kullanıcının bildirdiği F401 yerelde aynı Ruff komutuyla yeniden üretildi, yalnız kullanılmayan Reservation importu kaldırıldı. GitHub #13/#14 gerçek job/step kayıtları ve Ruff kesitleri alındı. CI kontrolleri incelendi; migration, PostgreSQL test/kapsam ve iki tarayıcı koşusu yürütüldü. Gerçek sonuçlar CI_F401_FIX.md ve kanıt klasörüne yazıldı. CI YAML, eşikler veya testler gevşetilmedi. Kullanıcı bu turda mevcut dala push izni verdi; main/merge yetkisi vermedi. İnsan katkısı veya uzak CI başarısı uydurulmadı.

- **AI-17 (11.12.2026, OpenAI Codex, Aşama 4)** — Mevcut untracked CODE_REVIEW_PR2.md korundu. GitHub PR #2/#3 incelemeleri, gerçek onay/merge kayıtları ve Zeynep'in ayrı PR #4 düzeltme dalı okundu. Yerel dal yalnız kendi uzak cc48002 commitine ileri taşındı. Kendi dalındaki fakülte düzenleme ve ayrıcalıklı hesap açıkları önce iki başarısız regresyonla doğrulandı; Zeynep'in a5a1f35 kaynaklı form/queryset düzeltmeleri ve iki testi uyarlandı, parola/toplu eylem regresyonu ayrıca eklendi. Test ve kapsam gerçek çıktıları Asama4 kanıtında; PDF/DOCX/XLSX teslimler içerik ve sürüm açısından incelendi. İnsan review'larının gerçekleştiği, bağımsız UAT/kullanılabilirlik ve işveren onay kanıtının hâlâ beklendiği ayrıldı. İnsan veya Zeynep katkısı AI/Dilara katkısı gibi sahiplenilmedi. ASAMA4_FINAL_DURUM_RAPORU.md hazırlandı; push/merge veya GitHub mesajı gönderilmedi.

- **AI-18 (12.12.2026, OpenAI Codex, NFR-04 hazırlık ve arayüz ölçümü)** — Uygulama kodu değiştirilmeden normal arayüzden beş kurgusal öğrenci tekrarıyla rezervasyon/iptal/randevu işlemleri ölçüldü. 15 işlem başarılı; sonuçlar insan kullanılabilirliği yerine kullanılmadı. Yerel katılımcı kayıt formu, anonim rapor ve gerçek çıktılar hazırlandı. Katılımcı isimleri yalnız özel yerel kopyada tutuldu; ölçülmemiş süre/geri bildirim doldurulmadı. NFR-04 gerçek beş katılımcı ölçümü gelene kadar doğrulanmadı olarak bırakıldı. Raporun kullanıcı dili sade tutuldu; akademik katkı beyanı bu ayrı günlükte korundu.

- **AI-19 (12.12.2026, final tamamlama planı)** — Kullanıcının yeniden verdiği Downloads DOCX/PDF belgeleri okundu; DOCX'in depodakiyle birebir, yönerge metninin aynı olduğu doğrulandı. Mevcut PR ve kanıt durumuna göre ASAMA4_FINAL_DURUM_RAPORU.md içine sıralı final planı eklendi. Yeni test, kod/arayüz değişikliği, insan kabulü veya onay iddia edilmedi; önceki yerel değişiklikler korundu. Push/merge yapılmadı.

## 12.12.2026 — final teslim hazırlığı

Codex/ChatGPT desteğiyle mevcut insan review kayıtları ve yönerge karşılaştırıldı; PostgreSQL/SQLite/Chrome/Firefox ve 20 kullanıcı 310 saniye Locust yürütüldü. Gerçek çıktılar Evidence/Final altında; uygulama kodu değiştirilmedi. 23 PDF güncel eklerle ve 4 XLSX yeni sayfalarla güncellendi; eski değerler ve PDF kaynak arşivi korundu. PDF render ve XLSX formül girdi değişimi kontrol edildi. Kullanıcı tarafından bildirilen süreler K01–K05 olarak kaydedildi; tarih/sürüm/yardımsızlık/geri bildirim uydurulmadı. Beş bağımsız UAT formu Not Run kaldı; işveren onayı üretilmedi. GitHub snapshot PR4 için gerçek Dilara onayını doğruladı. Final ZIP'leri kişisel veri/sır/yerel DB/bağımlılık olmadan hazırlandı; kullanıcının açık yetkisiyle kendi dala commit/push ve final PR işlemi yapılır, main'e merge yapılmaz. Otomatik üretilen raporların sorumluluğunu ve sunum öncesi insan incelemesini ekip üstlenmelidir.

## 12.12.2026 - karşılıklı inceleme kapanış belgeleri

GitHub PR #2/#3/#4/#5 kayıtları mevcut Git yetkisiyle okundu. Dilara’nın manuel PR #4 inceleme beyanı, gerçek APPROVED kaydı ve PR #2 kabul yorumu belgelendi; otomasyon review/yorum göndermedi. Zeynep’in PR #3 değişiklik talebi/cc48002 onayı ve PR #4 geliştirici açıklaması korundu. Code_Review_Report.pdf ve Individual_Contributions.pdf yeni bilgiyle güncellendi; önceki PDF’ler ve Zeynep’in özgün PR #4 raporu tarihsel ek olarak korundu. Beş PR #4 test kanıtı birebir taşındı. Git merge-tree yalnız sanal entegrasyon sonucu üretti; main/index/uygulama değiştirilmedi. Tahmini puan yalnız code review kapanışı için 78’den 79’a çıkarıldı; insan UAT/onayları uydurulmadı. Tamamlanmış insan incelemeleri tekrar görev olarak yazılmadı.

## 12.12.2026 - kullanıcı tarafından yapılan merge sonrası kayıt

Kullanıcının PR #5 main merge’i bf34186 ve PR #2/#4 açıklamalı kapanışları GitHub API ile doğrulandı. Main CI #32 success; kaynak/CI ağacı PR #5 ile aynı, beş Zeynep kanıtının hash’i korundu. Kod ve test değiştirilmedi. İki PDF’ye güncel durum eklendi, eski sayfalar aynen korundu; denetim/takip ve kalan işler güncellendi. Bağımsız UAT 5 Not Run ve puan 79/100 kaldı. Main’e yeni merge/push veya etiket değişimi yapılmadı.

## Son teknik kapanış - 12.12.2026

Codex/ChatGPT desteğiyle SMTP SSL/STARTTLS yapılandırma güvenliği ve 3 mock test eklendi. Gerçek SMTP hesabı/alıcı kontrolü olmadığından inbox teslimi Not Run. AST giriş problarıyla ayrı statement ölçümü geliştirildi ve küçük örnekle doğrulandı; disk uygulama kaynağı yeniden yazılmaz. Opcode tanısal denemesi nihai ölçüm sayılmadı. 200 testli PostgreSQL/SQLite koşuları, Ruff ve migration kontrolü gerçek çıktıyla raporlandı. UAT gönderildi beyanı kaydedildi; eski paketin SHA’sı bilinmiyor. İnsan onayları/katılımcı geri bildirimi veya bağımsız UAT üretilmedi. Test/RTM/Bug XLSX ve PDF’ler güncellendi, eski içerik korundu. Yeni kapsam dışı özellik yok; mevcut etiketler taşınmadı.

## Gmail devam hazırlığı

135556b ve başarılı PR #7 #36/#37 tekrar doğrulandı; aynı tam testler yinelenmedi. Özel .env 0600 izinle ve gitignore korumasıyla hazırlandı; sırlar okunarak çıktıya verilmedi. Kabuk değerlendirmeyen açık yerel yapılandırma okuyucusu ve dört sahte değerli yardımcı test eklendi. Orijinal UAT ZIP manifesti salt okunur okundu, source_commit ve hash kaydedildi; dosya değiştirilmedi. Gerçek gönderim, inbox teyidi ve bağımsız UAT/onaylar henüz gerçekleşmiş gösterilmez.

## Gerçek SMTP kullanıcı teyidi

Kullanıcı gerçek Gmail teslimini, link doğrulamasını ve öğrenci girişini bildirdi. Kaynakları ayrılarak anonim CR03-SMTP-REAL-01 kanıtına işlendi. Posta kutusu otomasyonla okunmadı; bağımsız UAT/onay veya NFR-04 sonucu üretilmedi. Gizli bilgiler, gerçek adresler ve tokenler kaydedilmedi. Kod değiştirilmedi; tahmin yalnız SMTP kanıtı için 80’den 81’e çıktı.

- **12.12.2026, OpenAI Codex.** Son denetimde geçmiş ve güncel belgeleri karşılaştırdı, sayıları arşivlenen kayıtlarla kontrol etti, mevcut gerçek hata kayıtlarını Issue bağlantılarıyla eşledi ve belgeleri yeniden düzenledi. Zeynep'in kişisel PR notu kullanıcı tarafından yayımlandı. Testler hakkındaki beyanı kendi yorumundadır. Bağımsız UAT ve işveren onayları için yeni veri üretilmedi.

- **12.12.2026, OpenAI Codex.** Gelen UAT arşivini doğruladı, öğrenci numaralarını dışarıda bırakan kayıtlar üretti ve mevcut geliştirici testlerini seçerek regresyon çalıştırdı. Beş bağımsız Pass ve Koşullu Kabul kararı değerlendiriciye aittir. ChatGPT desteği alınan UAT-05, bağımsız ilk kullanım ölçümü sayılmadı.

## Nihai işveren kabul entegrasyonu

Gerçek Isveren_Final_Onay.zip CRC ve 11 hash doğrulandı. Özgünler özel arşivde, anonim kamu kopyaları ayrı. Ortak beyan imza olarak adlandırılmadı; bireysel boş alanlar doldurulmadı. PR22 ecf8036 tabanının tamamı korunarak RR04/05 kapak ve RTM eşitlemesi yapıldı. 27 hedefli regresyon geçti; yeni bağımsız test veya SMTP tekrarı üretilmedi. Tüm destek ve insan onayları kaynakları ayrılarak raporlandı.

## Son belge kalite düzeltmeleri

Belge envanteri ve tarihsel/güncel ayrımı kontrol edildi. PR22/23 merge, CI54 ve v1.1-teslim.2 durumları eşitlendi. STP öncelik kanıtı bulunmadı; özgün UAT ZIP erişilemedi. Mevcut kanıtlar tekrar okundu, yeni insan testi veya onay üretilmedi. Katkılar gerçek commit ve PR yazarlarıyla eşlendi.
