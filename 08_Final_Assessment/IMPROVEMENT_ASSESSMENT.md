> Güncel teslim notu: 12.12.2026 güncel durum: işverenlerin ortak nihai kararı Kabul. SRS v1.0, RR-01–RR-05 ve CR-03 onaylıdır. Bağımsız UAT 5 Pass / 0 Fail / 0 Blocked / 0 Not Run; yeniden değerlendirmede yeni bağımsız test yapılmadı. Gerçek Gmail teslimi, doğrulama ve öğrenci girişi teyit edildi; tekrar gönderim yapılmadı. PR #22 ve #23 main dalına birleştirildi. Main referansı cac06977943f95adf7e92ff0e5ab1191b9459ebc. Merge sonrası CI #54 başarılı (test, Chromium, Firefox). v1.1-teslim.2 bu main commit’ini gösterir. Bu belge düzeltmeleri ayrı PR ile sunulur; mevcut etiketler değişmez. Yeni nihai etiket ancak düzeltme PR’sinin merge işleminden sonra oluşturulabilir.
> Aşağıdaki önceki aşama ve inceleme kayıtları tarihseldir; eski bekleyen işlemler güncel yapılacaklar listesi değildir.

# 10 Aralık 2026 iyileştirme değerlendirmesi

Teknik uygulama ve yerel doğrulama tamamlandı; insan kabulü bekliyor. Çalışma `5927b26` üzerinden temiz alanda, `dilara/proje-iyilestirme` branch'inde yürütüldü. Yerel `Dilara-Bebek` Git kimliği değiştirilmedi. Ekip arkadaşının geçmişi, v1.0/v1.1 etiketleri ve işverenin özgün DOCX/PDF dosyaları korundu. Push, merge ve force push yapılmadı.

## Ön inceleme ve kapsam

Klasörler, kaynak modülleri, modeller/geçişler, testler, şablonlar/statikler, bağımlılıklar, CI, yerel Git geçmişi, işveren DOCX'i, dokuz sayfalık yönerge, ekip görevleri ve mevcut PDF/XLSX/Markdown raporları incelendi. Depoda gerçek uygulama veritabanı verilmedi; modeller ve migration şeması ile yeni sentetik SQLite/PostgreSQL veritabanları incelendi. Uzak özel depo/CI bu oturumda sorgulanmadı; mevcut kanıt dosyaları ve yerel remote referansları okundu.

Onaylı SRS v1.0 yok. Kaynak DOCX v0.1 esas alındı. Önceki analizdeki AC sayısı 35 yerine kaynaktaki **36** olarak düzeltildi. 17 FR, 6 NFR, 8 BR, 10 US, 36 AC, 5 UC, 4 BG ve 7 ekran ayrı satırlar halinde [güncel matrise](../02_Test_Planning/Traceability_Matrix.xlsx) ve [JSON eşlemesine](../02_Test_Planning/Improvement_Traceability.json) bağlandı. Teknik kontroller 91/93 kimliği değerlendiriyor; insan ölçümü isteyen NFR-04/BG-02 Not Run. Bu oran, bağımsız kabul anlamına gelmez.

## Bulunan sorunlar ve uygulanan düzeltmeler

- **BUG-02:** Konu uzunluğu yalnızca formda denetleniyordu. Servise de 10–200 karakter kontrolü, DB'ye konu uzunluğu kısıtı eklendi.
- **BUG-03:** Servisler eski kullanıcı nesnesinin rol/pasiflik bilgisini kabul ediyordu. Güncel hesap satırı transaction kilidi altında tekrar denetleniyor; randevu iptal/karar/kaldırma işlemleri ortak kilit sırasını izliyor.
- **BUG-04:** Oda kapatma işlemi doğrudan iptal ediyordu. İleri tarihli aktif kayıt sayısı ve açık onay/vazgeç adımı eklendi; onay anında yeni kayıtlar da tekrar denetleniyor.
- **BUG-05:** Yinelenen oda adı HTTP 500 üretiyordu. Yönetim formuna alan yanında Türkçe hata ve aynı fakültedeki eş zamanlı eklemeleri serileştiren kilit eklendi.
- **BUG-06:** Ofis saati ekleme sayfası düzenleme başlığı gösteriyordu. Django'nun `block` değişkeniyle çakışan bağlam adı değiştirildi.
- **BUG-07:** CSRF reddi İngilizce teknik sayfa gösteriyordu. Türkçe genel hata görünümü eklendi.

Ek iyileştirmeler: küçük/büyük harf duyarsız e-posta benzersizliği, geçerli durum/pozitif süre/kişi sayısı DB kısıtları, doğru yönetici rolüyle superuser oluşturma, yönetim rol sınırı, yerel SQLite IMMEDIATE işlemleri, isteğe bağlı HTTPS çerez ayarları. Veri silen migration eklenmedi.

UI'da ortak Türkçe yönetim adları ve görünüm, yinelenmeyen tarih alanı kimlikleri, rezervasyon numarası/özeti, konu sayacı, ekip kişi alanı davranışı, yüklenme durumu, boş durum bağlantıları, 60 dakika açıklaması, klavye atlama bağlantısı ve görünür odak eklendi. Müsait/dolu/kapalı/geçmiş durumları metinle ayrılır. Gerçek veri yerine sahte çalışan ekran kurulmadı; uygulama test DB kayıtlarını kullandı.

## Gerçek sonuçlar

Başlangıç: SQLite 44 Pass/1 PostgreSQL Skip; PostgreSQL 45 Pass. Son koşu: **127 PostgreSQL Pass, Fail/Error/Skip 0**; SQLite **117 Pass/10 PostgreSQL Skip**. 18 birim, 99 olağan entegrasyon ve 10 transaction yarışı testidir. Aynı oda/randevu dilimi, aynı öğrencinin iki aktif rezervasyon kotası, aynı akademisyen/gün kotası, oda kapatma sırasında rezervasyon, blok düzenleme/kaldırma sırasında talep, iptal sırasında onay ve eş zamanlı beşinci giriş hatası kontrol edildi.

İstenen 0/1/3/4 saat, dün/bugün/+7/+8, ekip 1/2/6/7, kapasite 0/1/12/13, 59/60/61 dakika, 4/5/6 giriş ve 9/10/200/201 konu sınırları geçti. Bekleyen talebin süresinin dolması, onaylı randevu/oda tamamlanması ve terminal geçişlerin reddi sınandı. Yetki/sahiplik, CSRF, XSS kaçışı, ORM girdileri, pasif oturum ve şifre hash kontrolleri yapıldı.

Gerçek Chrome for Testing 159.0.8154.6 ve Firefox 159.0'da **15'er sistem testi** geçti. E-01–E-07 ve alt ekranlarda 1366×768/390×768, yatay taşma, alan etiketleri, kimlik tekrarı ve klavye kontrolü yapıldı. [Ekran kanıtları](../05_Dynamic_Testing/Evidence/Improvement/Screens/) saklandı. Bu çalışma WCAG sertifikasyonu veya gerçek kullanıcı araştırması değildir; yerel tarih/saat kontrolü işletim sistemi diline göre biçimlenebilir.

NFR-01: yeni izole PostgreSQL'de 30 oda, 1000 geçmiş rezervasyon, 20 sentetik kullanıcı; kullanıcılar hazır olduktan sonra **309,82 saniye**, **10.878 istek, 0 hata**. Takvim p95 **89 ms**, rezervasyon p95 **230 ms**, toplam p95 **190 ms**. İlk koşu **297,6 saniye** sürdüğü için başarılı sayılmadı; [eksik süreli ham çıktı](../05_Dynamic_Testing/Evidence/Improvement/Performance-Incomplete/) korundu. Eşik gevşetilmedi. Aynı makinedeki başka doğrulamalar da işlem yükü oluşturdu; farklı donanım için sonuç yeniden ölçülmelidir.

NFR-05: iki gerçek sunucu sürecinde aynı geçici SQLite dosyasındaki rezervasyon/oda/durum/oturum korundu; HTTP **200/200**. Coverage.py: **736/764 (%96,34)** yürütülebilir satır, **124/142 (%87,32)** dal. Önceki karşılaştırma **599/644 (%93,01)** ve **93/118 (%78,81)** idi; önceki koşu SQLite, sonraki PostgreSQL olduğu için DB farkı raporda belirtilir. Araç ayarları aynıdır; testler/geçişler/seed_demo ve config kapsam sınırları açıklanır.

Ruff E4/E7/E9/F: 0 bulgu. Üretim kodunda Bandit: önce/sonra 0; testlerdeki sentetik parola sabitleri ayrıca raporlanmıştır. Radon apps kapsamı LOC 922→1088, en yüksek CC 14→16, ortalama MI 78,60→76,26. Artan karmaşıklık ve ölçülmeyen bağımsız kod tekrarı metriği gizlenmedi. Sıfır araç bulgusu tam güvenlik garantisi değildir.

## Belge ve dosya değişiklikleri

Uygulama değişiklikleri `apps/accounts`, `apps/appointments`, `apps/rooms`, `config/settings.py`, şablonlar ve statiklerde; test ekleri ilgili uygulamalarda ve `tests/verification`, `tests/performance` içindedir. CI hesap testlerini, ayrı kapsam eşiklerini ve iki tarayıcıyı içerir. Yeni CI uzakta çalıştırılmadı.

RTM/Test Cases/Bug Report XLSX dosyalarına yeni sayfalar eklendi; eski hücre ve formüller birebir karşılaştırıldı. Birim/entegrasyon/sistem, statik analiz, değişiklik/regresyon ve final kalite/V&V/AI raporları güncellendi. Özgün kopyalar kendi klasörlerindeki `Archive/v1.1/` altında korunur. [Teknik inceleme](../04_Static_Verification/Improvement_Review.pdf) ve [beş katılımcılı plan/form](../06_Validation/Usability_Test_Plan.pdf) eklendi. İnsan Code Review ve UAT raporları doldurulmuş gibi değiştirilmedi.

Kod/test commitleri:

- `fdcc238` — Servis yetkileri, veri kısıtları ve sayılı oda kapatma onayı.
- `f93d0c0` — Türkçe arayüz, yönetim formu, başlık düzeltmesi ve gerçek tarayıcı kanıtları.
- `f1cec70` — Kabul kriterleri, rol matrisi, sınır/durum/yarış testleri, performans/kalıcılık/kapsam kanıtları ve CI.

Son dokümantasyon commit'i `git log --oneline 5927b26..HEAD` ile görülebilir. Önceki commitler değiştirilmedi; geriye tarihli veya başka kişi adına commit üretilmedi. Git yazarı insan tarafından her satırın elle üretildiği iddiası değildir; [AI günlüğü](../AI_USAGE_LOG.md) gerçek katkıyı açıklar.

## Kalan engeller ve teslim kararı

- **NFR-04/BG-02:** Beş gerçek ilk kullanıcı ve üç görev ölçümü yapılmadı; plan ve boş kayıtlar hazır.
- **Bağımsız UAT ve insan PR incelemesi:** Değerlendirici grup/iki öğrenci yürütmeli; AI bunu onların adına tamamlamadı.
- **İşveren onayı:** SRS v1.0, Requirements Review kararları ve gereksinim belirsizlikleri bekler. Başlamış rezervasyon tanımı, blok düzenleme/pasif hesap politikası, akademisyen hesap kuralları, gerçek okul uzantısı ve mevcut ekiplerin altına kapasite indirme konusu sessizce değiştirilmedi.
- **Süreç ve GitHub:** İlk commit plan ve kodu birlikte içeriyor; kod öncesi kayıt geriye dönük üretilemez. Yeni yerel bulgular için GitHub Issue açılmadı. Yeni branch'in CI'si, push/merge ve son teslim erişimi kullanıcı incelemesi sonrası ele alınmalı.
- **Ortam:** Yerel Python 3.12 `libexpat`/pip sorunu nedeniyle kullanılmadı; gerçek ölçüm Python 3.14.0/PostgreSQL 18.6 ile yapıldı. CI mevcut Python 3.12/PostgreSQL 16 ayarını koruyor. Üretim veritabanına, gerçek hesaplara veya ücretli servise dokunulmadı.

Teknik uygulama ve kanıt paketi incelemeye hazırdır; bağımsız kabul kararı verilmemiştir. Kurulum, çalıştırma ve tekrar test komutları [README](../README.md) içindedir. Yüksek test kapsamı hatasızlık garantisi değildir.

## 10.12.2026 — PR #3 CI F401 düzeltmesi

Django doğrulama #13 (push) ve #14 (PR) Ruff F401 nedeniyle test/kapsam adımına ulaşamadan durdu. Kullanılmayan tek import kaldırıldı; CI kuralları ve testler korundu. Yerel Ruff/migration başarılı; PostgreSQL 190 başarılı/3 atlanan; Chromium ve Firefox 20'şer başarılı; satır kapsamı %95,01, dal kapsamı %83,72. Ortam farkları, gerçek başarısız GitHub bağlantıları ve ham kanıtlar [CI hata kaydında](../07_Defect_Management/CI_F401_FIX.md) ayrıntılıdır. Bu ek tarihli bir düzeltme kaydıdır; önceki PDF/XLSX teslim kanıtlarını veya insan onaylarını değiştirmez.
