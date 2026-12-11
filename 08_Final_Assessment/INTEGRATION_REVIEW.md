# Kontrollü entegrasyon incelemesi — 10 Aralık 2026

Çalışma dalı `dilara/proje-iyilestirme`; başlangıç `e1f79a5`, seçilerek incelenen kaynak `origin/gelistirme/arayuz-ve-hesap-guncellemeleri` / `987ea969375b6756c5d0db76a120a15e1bd46766`. Kaynak commitin tamamı Git merge ile alınmadı; uygun parçalar mevcut dosyalara işlenerek birleştirildi. Bu nedenle kaynak dal Git geçmişinde tamamen birleşmiş görünmez. Kaynakta bulunan kapsam dışı kodlar sonraki bir merge sırasında yeniden değerlendirilmelidir.

Entegrasyondan önce `backup/dilara-proje-iyilestirme-pre-entegrasyon-20261210-e1f79a5` yerel yedeği oluşturuldu. `fdcc238`, `f93d0c0`, `f1cec70`, `e1f79a5` geçmişi korundu. Main `5927b26` üzerinde kaldı. Git kimliği değiştirilmedi; geçmiş düzenleme, push ve force push yapılmadı. Kaynak branch ve eski test kanıtları korundu. [Makine denetim kaydı](../05_Dynamic_Testing/Evidence/Integration/provenance-audit.json) kaynak dosya SHA-256 değerlerini, korunan test adlarını ve koruma kontrollerini içerir.

## İşlev ve güvenlik kararları

Zeynep'in oda/akademisyen kartları, fakülte filtresi, saat tablosu, akademisyen panelinin bekleyen/geçmiş ayrımı, yönetim kısayolları, mobil menü ve Hesabım sayfası alındı. Yeni bir arayüz tasarlanmadı. Dilara'nın gerçek servis bağlantıları, Türkçe doğrulamalar, 60 dakika açıklamaları, rezervasyon özeti, karakter sayacı, onay pencereleri, erişilebilir odak/atlama bağlantısı ve kapalı oda davranışı korundu. Takvimden seçim hem tarihi hem saati forma aktarır; tarih alanlarının kimlikleri benzersizdir. Görünen rol ve yönetim bağlantısı sunucudaki `can_manage` koşuluyla tutarlıdır; girişteki rol seçimi yetki vermez.

Hesabım tüm giriş yapmış roller içindir. Ad ve soyad dışında hesap alanı kabul edilmez. Şifre değiştirmek mevcut şifreyi, eşleşen 8–20 karakterli, harf ve rakam içeren yeni şifreyi gerektirir. Parola hashlenir; mevcut oturum sürer, diğer oturumların eski kimlik doğrulama hash'i geçersiz kalır. POST sırasında güncel aktif kullanıcı transaction içinde kilitlenir; eş zamanlı iki işlem aynı eski şifreyle iki ayrı değişikliği onaylayamaz. CSRF, işlem türü, HTTP metodu, sahiplik ve sahte rol/yetki alanları test edildi.

FR-16 panelden akademisyen hesabı açmayı tanımlar. Kaynaktaki `account_role=admin` ile `is_superuser=True` oluşturma seçeneği alınmadı. Panel bu alanla yapılan sahte isteği mevcut süper kullanıcı için de reddeder. Yetkilendirilmiş yönetici hesap değişikliğinde rol/staff/superuser yükseltemez. İlk yönetici için mevcut `createsuperuser` komutu korunur. Panelden ek tam yetkili yönetici oluşturmak işveren kapsam kararı gerektirir; böyle bir onay uydurulmadı.

İşveren Tablo 2 kapsamı doğrultusunda e-posta doğrulama, e-posta ile şifre sıfırlama, gönderim yardımcıları, reset/doğrulama URL ve şablonları, SMTP ayarları ve etkinleştirme bayrakları alınmadı. Ortamda `EMAIL_ACCOUNT_FLOWS=1` olsa bile bu özellikleri etkinleştirecek uygulama kodu yoktur. Giriş ve kayıt posta hizmeti gerektirmez. Bildirim, mobil uygulama, üniversite sistemi entegrasyonu ve tekrarlayan rezervasyon eklenmedi.

## Kota, doluluk ve durum geçişi

Bu entegrasyon talebindeki Tablo 5 / BR-06 değerlendirmesiyle kota `status=active AND starts_at > server_now` olarak hesaplanır. Henüz başlamamış en fazla iki rezervasyon vardır. Tam başlangıç anında kayıt kotadan çıkar. Başlamış kaydın durumu bitişe kadar Aktif kalır; bu durumun adı fiziksel dolulukla birlikte değerlendirilir, kota filtresiyle eşitlenmez.

Devam eden rezervasyonun saat kayıtları korunur; örneğin 10:00–12:00 rezervasyonu saat 10:30'da kotaya girmez ama 11:00 dilimi hâlâ Dolu'dur. Aynı oda/saatte yeni rezervasyon veritabanındaki benzersiz slot kısıtıyla da engellenir. Devam eden rezervasyon varken oda arşivlenemez. Oda kapatma yalnızca gelecekte başlayacak kayıtları iptal eder; başlamış kayıt korunur. Yeniden açma iptal edilmiş kayıtları canlandırmaz. Bitişte Tamamlandı geçişi, mevcut okuma/servis sırasında senkronizasyon yaklaşımıyla sürer; zamanlayıcı eklenmedi.

Önceki GAP-01 önerisi ve iyileştirme PDF'leri tarihli kayıttır. Bu değişiklik orijinal gereksinimi yeniden yazmaz veya işveren v1.0 onayı sayılmaz. Uygulanan teknik yorum [gereksinim ekinde](../REQUIREMENTS_GAP_ANALYSIS.md) ayrıca kayıtlıdır.

## Accounts migration dallanması

Dilara'nın `0003_alter_user_options_alter_user_managers_and_more` ve `0004_alter_user_email_alter_user_faculty_alter_user_role` geçişleri değişmedi. Zeynep'in `0003_user_email_verified` dosyası özgün haliyle alındı. Yeni `0005_merge_account_histories` iki yaprağa bağımlı ve işlem listesi boştur. `0006_alter_user_email_verified` yalnızca alanın form düzenlenebilirliğini kapatır. Numara eşitliği nedeniyle mevcut geçişler yeniden adlandırılmadı, geçmiş migration kaydı silinmedi ve `--fake` kullanılmadı.

`email_verified` yalnızca eski Zeynep veritabanıyla uyumlu, kullanılmayan tarihsel bir sütundur. False değer dahil mevcut veri korunur; giriş/kayıt bu alana bakmaz, hiçbir kullanıcı ekranı alanı yönetmez. Alanın varsayılan True olması gerçek e-posta doğrulama kanıtı değildir. Silme migration'ı kullanılmayarak veri kaybı önlenmiştir.

Temiz veritabanı bütün geçiş zincirini uygular. `MigrationExecutor` testleri ortak v1.1, Dilara ve Zeynep şemalarından son şemaya ilerler; kullanıcı kimliği, şifre hash'i, kilit/sayaç, fakülte/oda, rezervasyon/slot, ofis saati/randevu ve randevu durumu korunur. Zeynep şemasındaki False metaveri ayrıca doğrulanır. SQLite ve PostgreSQL üzerinde yürütüldü. Büyük/küçük harfle yinelenen eski e-postada benzersizlik kısıtı geçişi durdurur; test iki kaydın da kaldığını doğrular. Bu durumda gerçek verinin nasıl düzeltileceği hesap sahibi/işveren incelemesi gerektirir; otomatik silme/birleştirme yapılmaz.

Mevcut veriye uygulamadan önce veritabanı yedeği ve `migrate --plan` incelemesi gerekir. Bu çalışma yalnızca geçici test veritabanları ve ayrı sentetik ölçüm veritabanlarında yazma yaptı; gerçek mevcut veritabanına migration uygulanmadı. Git dalı yedeği veritabanı yedeğinin yerine geçmez.

## Ortak değişen 26 dosyanın ayrı kararları

Karşılaştırma ortak ata `5927b26` ile iki uç commit arasındadır. Aşağıdaki her dosyanın iki dal farkı incelendi; bir tarafın dosyası diğerinin üzerine topluca geçirilmedi.

1. `.github/workflows/ci.yml`: Dilara sürümü korundu; hesap testleri zaten dahil, ayrıca kapsam eşiği ve iki tarayıcı işi vardır. Uzak CI çalıştırılmadı.
2. `apps/accounts/forms.py`: kayıt/giriş sınırları korundu; profil ve mevcut şifreyle değiştirme alındı, reset/doğrulama formları alınmadı.
3. `apps/accounts/models.py`: normalize e-posta, yönetici koşulu, özel manager ve benzersizlik korundu; yalnızca tarihsel metaveri alanı eklendi.
4. `apps/accounts/views.py`: transaction içinde beş deneme/15 dakika kilidi korundu; bilgilendirici rol seçimi alındı, e-posta akışları alınmadı. Profil yazımı ayrı `profile.py` modülündedir.
5. `apps/appointments/browser_tests.py`: mevcut 15 test korundu; Zeynep'in iki testi ve mobil çıkış yardımcısı birleştirildi; üç rolün Hesabım ekranı taramaya eklendi.
6. `apps/appointments/views.py`: rol/servis kontrolleri ve `office_block` bağlamı korundu; bekleyen ve geçmiş sorguları arayüze bağlandı.
7. `apps/rooms/admin.py`: fakülte kilidi, yinelenen oda adı doğrulaması, rol kapısı ve sayılı kapatma onayı korundu; açık oda filtresi/boş seçim uyarısı ve yönetim ana sayfası alındı.
8. `apps/rooms/services.py`: yalnızca gelecek kota filtresi değişti; kullanıcı/oda kilidi, katı tip/sınır doğrulama, iç transaction ve benzersiz slot davranışı korundu.
9. `apps/rooms/test_management.py`: Dilara'nın iki adımlı onay yardımcısı ve testleri korundu; Zeynep'in kapatma öncesi önizleme/durum kontrolleri mevcut teste eklendi. Yeni rol testleri ayrı modüllerdedir.
10. `apps/rooms/views.py`: Dilara sürümü korundu; `calendar` öneki zaten çakışmasızdır, `day` bağlamı kullanıldı. Zeynep'in tarih/saat aktarımı JS ile uyarlandı.
11. `config/settings.py`: Dilara'nın güvenli oturum/HTTPS/CSRF/test ayarları korundu; SMTP ve reset ayarları alınmadı.
12. `static/campus.css`: önceki erişilebilirlik ve temel stiller korundu; yalnızca rol seçimi stilleri eklendi. Yeni düzen kaynak CSS dosyalarıyla gelir.
13. `static/campus.js`: onay, yükleniyor, özet ve karakter sayacı korundu; slot tarih aktarımı, mobil menü ve Escape davranışı eklendi.
14. `templates/academic_panel.html`: Zeynep düzeni; gerçek bekleyen/geçmiş listeleri ve mevcut POST işlemleri.
15. `templates/appointment_form.html`: Zeynep düzeni; 20 dakika, günlük tek randevu, konu sınırı, `aria-describedby` ve sayaç korundu.
16. `templates/appointment_history.html`: kaynak kart düzeni; gerçek durumlar, 60 dakika açıklaması ve iptal onayı korundu.
17. `templates/availability.html`: kaynak müsaitlik düzeni; gerçek servis slotları ve durum metinleri kullanıldı.
18. `templates/base.html`: kaynak menü/Hesabım bağlantısı; Dilara atlama bağlantısı, mesajlar ve Türkiye saati altlığı korundu. Yönetim görünürlüğü `can_manage` kullanır.
19. `templates/block_form.html`: kaynak düzen; Django'nun `block` adıyla çakışmayı önleyen `office_block` ve doğru düzenleme başlığı korundu.
20. `templates/history.html`: kaynak kartlar; rezervasyon numarası, fakülte, 60 dakika ve süresi dolmuş iptal açıklaması korundu.
21. `templates/rooms.html`: kaynak oda kartları/filtresi; 08:00–22:00 açıklaması, kapasite, açık/kapalı yazıları ve test işareti korundu.
22. `templates/schedule.html`: kaynak düzen; mevcut form kimlikleri, özet, kapasite, tarih alanı öneki ve yeni kota/doluluk açıklaması birleştirildi.
23. `08_Final_Assessment/TEAM_HANDOFF.md`: iki dalın geçmişi korundu; bağımsız değerlendirme kayıt formu ve entegrasyon incelemesine bağlantı eklendi.
24. `AI_USAGE_LOG.md`: Dilara'nın AI-05–08 kayıtları korundu; Zeynep dalındaki farklı AI-05 kaydı kaynak commit belirtilerek ayrı kaydedildi; yeni AI katkısı eklendi.
25. `DELIVERABLE_CHECKLIST.md`: tarihli önceki sonuçlar korundu; bu entegrasyon ve bekleyen insan kararları ayrı ektir.
26. `README.md`: çalıştırma mimarisi/komutları korundu; güncel sonuçlar, güvenli migration, Hesabım, kota yorumu ve tarihli rapor ayrımı güncellendi.

`apps/...`, `config/...`, `static/...`, `templates/...` yolları `03_Application/src/` altındadır. Ayrıca ortak olmayan yeni profil/statik/parça şablonları, hesap migration'ları ve testler yukarıdaki kararlarla değerlendirildi. Kaynak `auth.html` içindeki reset bağlantıları taşınmadı. Zeynep'in boş bağımsız değerlendirme formu [DEGERLENDIRME_KAYDI.md](../06_Validation/DEGERLENDIRME_KAYDI.md) olarak alındı; hiçbir hücre insan testi yapılmış gibi doldurulmadı.

## Testlerin korunması ve kalan kararlar

Dilara'nın 127 backend ve 15 tarayıcı test adı korundu. AC-03.1 oda kartı sayımı yalnızca yeni CSS sınıfına bağımlı olmayan `data-testid` seçicisine taşındı; beklenen üç oda değişmedi. Zeynep'in altı profil testi değişmeden çalışır; onaylı randevu iptali, başlayan rezervasyon kotası, doğrudan kayıt, takvim aktarımı ve mobil profil testleri de alındı. Öğrencinin yönetici açamaması testinde mevcut daha güçlü 403 sınırı korundu. İki reset testi ve panelden süper yönetici açma testi gerekçeleriyle Skip olarak tutulur; bunlar başarılı test sayılmaz. Özgün kaynaklar [referans klasöründedir](../03_Application/tests/reference/zeynep-987ea96/).

[Gerçek test raporu](../05_Dynamic_Testing/INTEGRATION_TEST_REPORT.md), [güncel izlenebilirlik](../02_Test_Planning/Integration_Traceability.json) ve [ham yürütmeler](../05_Dynamic_Testing/Evidence/Integration/) bu revizyonun teknik kanıtıdır. Önceki PDF/XLSX ve Improvement kanıtları önceki revizyona aittir; üzerine yazılmadı. Bu ekler entegrasyonun güncel teslim karşılığıdır.

Onaylı gereksinim v1.0, gerçek beş katılımcılı NFR-04/BG-02, bağımsız UAT ve insan PR incelemeleri bekler. Tam yetkili yönetici açma kapsamı ve önceki GAP kararları işverenin sorumluluğundadır. Bu çalışma teknik entegrasyonu tamamlar; işveren/kullanıcı kabulü beyan etmez.

## Yerel commitler ve değişen dosyalar

- `c961602`: arayüz/Hesabım, güvenli profil/şifre yazımı, migration birleşimi, kota/doluluk ve ilgili testler.
- `2c7d681`: korunmuş kaynak testleri, genişletilmiş yönetim ekranları, gerçek regresyon/yük/kapsam kanıtları ve RTM eki.
- Bu belge, README, AI kaydı, gereksinim yorum eki, insan formu ve teslim kontrolü ayrı dokümantasyon commit'inde kaydedilir. Tam güncel liste `git log --oneline e1f79a5..HEAD` ile alınır.

[Dosya manifesti](INTEGRATION_CHANGED_FILES.txt) başlangıçtan itibaren tüm kaynak/belge/kanıt yollarını içerir. Kanıt dosyaları arasında araçların özgün CRLF/boşluk biçimi ve referans testlerin özgün son boş satırları korunmuştur; üretim kodu/belgelerde whitespace ve Ruff kontrolleri temizdir. Bilinen özel anahtar/token imzalarıyla sınırlı taramada yeni dosyalarda bulgu çıkmadı; bu tarama tüm sır türlerini tespit ettiği iddiası taşımaz.
