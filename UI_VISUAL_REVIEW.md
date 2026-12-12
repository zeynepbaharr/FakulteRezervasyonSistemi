> Güncel teslim notu: 12.12.2026 güncel durum: işverenlerin ortak nihai kararı Kabul. SRS v1.0, RR-01–RR-05 ve CR-03 onaylıdır. Bağımsız UAT 5 Pass / 0 Fail / 0 Blocked / 0 Not Run; yeniden değerlendirmede yeni bağımsız test yapılmadı. Gerçek Gmail teslimi, doğrulama ve öğrenci girişi teyit edildi; tekrar gönderim yapılmadı. PR #22 ve #23 main dalına birleştirildi. Main referansı cac06977943f95adf7e92ff0e5ab1191b9459ebc. Merge sonrası CI #54 başarılı (test, Chromium, Firefox). v1.1-teslim.2 bu main commit’ini gösterir. Bu belge düzeltmeleri ayrı PR ile sunulur; mevcut etiketler değişmez. Yeni nihai etiket ancak düzeltme PR’sinin merge işleminden sonra oluşturulabilir.
> Aşağıdaki önceki aşama ve inceleme kayıtları tarihseldir; eski bekleyen işlemler güncel yapılacaklar listesi değildir.

# Aşama 3.1 — Arayüz görsel incelemesi

10.12.2026 · `dilara/proje-iyilestirme` · Yerel yedek: `backup/asama31-oncesi-20261210` (`9efab49`). Tasarımın kullanıcı tarafından manuel kabulü bekleniyor. Push/merge yapılmadı.

## Uygulanan tasarım

Ürün paleti `static/tokens.css` içinde tek kaynaktan tanımlandı. Renkler üniversitenin resmî renkleri olarak sunulmaz. Sans-serif tipografi, 240 px yan menü, sade üst çubuk, ince kenarlıklar, 8–10 px köşeler, mavi birincil işlemler ve metinli durum etiketleri üç rolde ortaktır. Mobil menü mevcut erişilebilir JavaScript ile çalışır. Stok fotoğraf ve büyük karşılama görselleri kaldırıldı.

`campus.css` ortak bileşenleri yönetir; `campus-admin.css` Django form ve tablolarını aynı sisteme uyarlar. Kullanılmayan `workspace.css`, `profile.css`, `faculty-admin.css` kaldırıldı. Django otomatik koyu tema dosyaları ve tema düğmesi yüklenmez; işletim sistemi tercihi değişse de uygulama açık kalır. Yeni bağımlılık eklenmedi.

Öğrenci özeti gerçek kota ve yaklaşan kayıtları kullanır. Oda filtreleri birlikte, takvim ve rezervasyon özeti masaüstünde iki sütunda, mobilde alt alta gösterilir. 14 saat kutusu okunabilir büyüklüktedir. Akademisyen arama, randevu talebi, ofis saatleri, işlem geçmişleri, Hesabım ve hata sayfaları ortak bileşenlerle düzenlendi. Yönetici liste başlıkları ve filtreleri sadeleştirildi; arama/eylem düğmelerindeki eski gradyanlar kaldırıldı.

## İncelemede bulunan ve giderilen sorunlar

- Django `html[data-theme=light]` değişkenlerinin ürün paletini ezmesi: ortak token seçicisinin önceliği düzeltildi.
- Yönetici sayfa konumu bağlantılarının beyaz zeminde kaybolması: bağlantı renkleri açıkça ortak palete bağlandı.
- Firefox mobil formlarında `responsive.css` içindeki viewport tabanlı genişliğin alanları kart dışında kesmesi: alan kapsayıcıları panel genişliğine bağlandı. Tarayıcı testine alan/kart sınır kontrolü eklendi.
- Geçmiş/dolu saatlerin seçili gibi işaretlenmesi: görsel seçim yalnızca müsait kutulara uygulanır. Sunucu doğrulaması korunur.
- Akademisyen profilinde iki menü öğesinin aynı anda aktif görünmesi düzeltildi.
- Boş doğrulama tarihinin `None` görünmesi yerine “Kaydedilmedi” gösterilir.

## Korunan sınırlar

Servisler, modeller, migration'lar, veritabanı kısıtları, CI ve rezervasyon/randevu kuralları değişmedi. E-posta doğrulama, CSRF, oturum kontrolleri ve şifre güvenliği korundu. Yönetim ekranları Django'nun mevcut CRUD ve yetkilendirmesini kullanır. Teknik grup yönetimi normal navigasyondan çıkarıldı; doğrudan grup URL'leri süper kullanıcıyla sınırlandı. Teknik bakım silinmedi. Bu sınır için model izni verilmiş normal yöneticiye 403, süper kullanıcıya 200 testi eklendi. Hesap oluşturma formuna yeni rol veya yetki alanı eklenmedi.

## Ekran bazlı önce / sonra

Aşağıdaki görüntüler gerçek Playwright tarayıcı oturumlarından alınmıştır. Önceki kanıtlar değiştirilmedi. Bağlantılar 1366 px karşılaştırmasını açar; aynı ekranın `1920`, `768`, `390` son ekli görüntüleri de ilgili klasörlerde bulunur. Masaüstü yüksekliği 768 (1920 genişlikte 1080), tablet/mobil yüksekliği 768 px'dir. Uzun ekranlar tam sayfa kaydedilir.

- **e01-login**: [önce](05_Dynamic_Testing/Evidence/Stage3/Screens-Release/chromium-e01-login-1366.png) · [sonra](05_Dynamic_Testing/Evidence/UI31/chromium-light/chromium-e01-login-1366.png).
- **e01-register**: [önce](05_Dynamic_Testing/Evidence/Stage3/Screens-Release/chromium-e01-register-1366.png) · [sonra](05_Dynamic_Testing/Evidence/UI31/chromium-light/chromium-e01-register-1366.png).
- **e02-rooms**: [önce](05_Dynamic_Testing/Evidence/Stage3/Screens-Release/chromium-e02-rooms-1366.png) · [sonra](05_Dynamic_Testing/Evidence/UI31/chromium-light/chromium-e02-rooms-1366.png).
- **e03-schedule**: [önce](05_Dynamic_Testing/Evidence/Stage3/Screens-Release/chromium-e03-schedule-1366.png) · [sonra](05_Dynamic_Testing/Evidence/UI31/chromium-light/chromium-e03-schedule-1366.png).
- **e04-appointments-empty**: [önce](05_Dynamic_Testing/Evidence/Stage3/Screens-Release/chromium-e04-appointments-empty-1366.png) · [sonra](05_Dynamic_Testing/Evidence/UI31/chromium-light/chromium-e04-appointments-empty-1366.png).
- **e04-reservations-empty**: [önce](05_Dynamic_Testing/Evidence/Stage3/Screens-Release/chromium-e04-reservations-empty-1366.png) · [sonra](05_Dynamic_Testing/Evidence/UI31/chromium-light/chromium-e04-reservations-empty-1366.png).
- **e05-academics**: [önce](05_Dynamic_Testing/Evidence/Stage3/Screens-Release/chromium-e05-academics-1366.png) · [sonra](05_Dynamic_Testing/Evidence/UI31/chromium-light/chromium-e05-academics-1366.png).
- **e05-availability**: [önce](05_Dynamic_Testing/Evidence/Stage3/Screens-Release/chromium-e05-availability-1366.png) · [sonra](05_Dynamic_Testing/Evidence/UI31/chromium-light/chromium-e05-availability-1366.png).
- **e05-request**: [önce](05_Dynamic_Testing/Evidence/Stage3/Screens-Release/chromium-e05-request-1366.png) · [sonra](05_Dynamic_Testing/Evidence/UI31/chromium-light/chromium-e05-request-1366.png).
- **e06-block-add**: [önce](05_Dynamic_Testing/Evidence/Stage3/Screens-Release/chromium-e06-block-add-1366.png) · [sonra](05_Dynamic_Testing/Evidence/UI31/chromium-light/chromium-e06-block-add-1366.png).
- **e06-block-edit**: [önce](05_Dynamic_Testing/Evidence/Stage3/Screens-Release/chromium-e06-block-edit-1366.png) · [sonra](05_Dynamic_Testing/Evidence/UI31/chromium-light/chromium-e06-block-edit-1366.png).
- **e06-panel**: [önce](05_Dynamic_Testing/Evidence/Stage3/Screens-Release/chromium-e06-panel-1366.png) · [sonra](05_Dynamic_Testing/Evidence/UI31/chromium-light/chromium-e06-panel-1366.png).
- **e07-academic-add**: [önce](05_Dynamic_Testing/Evidence/Stage3/Screens-Release/chromium-e07-academic-add-1366.png) · [sonra](05_Dynamic_Testing/Evidence/UI31/chromium-light/chromium-e07-academic-add-1366.png).
- **e07-academic-edit**: [önce](05_Dynamic_Testing/Evidence/Stage3/Screens-Release/chromium-e07-academic-edit-1366.png) · [sonra](05_Dynamic_Testing/Evidence/UI31/chromium-light/chromium-e07-academic-edit-1366.png).
- **e07-accounts**: [önce](05_Dynamic_Testing/Evidence/Stage3/Screens-Release/chromium-e07-accounts-1366.png) · [sonra](05_Dynamic_Testing/Evidence/UI31/chromium-light/chromium-e07-accounts-1366.png).
- **e07-admin-password**: [önce](05_Dynamic_Testing/Evidence/Stage3/Screens-Release/chromium-e07-admin-password-1366.png) · [sonra](05_Dynamic_Testing/Evidence/UI31/chromium-light/chromium-e07-admin-password-1366.png).
- **e07-faculties**: [önce](05_Dynamic_Testing/Evidence/Stage3/Screens-Release/chromium-e07-faculties-1366.png) · [sonra](05_Dynamic_Testing/Evidence/UI31/chromium-light/chromium-e07-faculties-1366.png).
- **e07-faculty-add**: [önce](05_Dynamic_Testing/Evidence/Stage3/Screens-Release/chromium-e07-faculty-add-1366.png) · [sonra](05_Dynamic_Testing/Evidence/UI31/chromium-light/chromium-e07-faculty-add-1366.png).
- **e07-faculty-edit**: [önce](05_Dynamic_Testing/Evidence/Stage3/Screens-Release/chromium-e07-faculty-edit-1366.png) · [sonra](05_Dynamic_Testing/Evidence/UI31/chromium-light/chromium-e07-faculty-edit-1366.png).
- **e07-faculty-protected-delete**: [önce](05_Dynamic_Testing/Evidence/Stage3/Screens-Release/chromium-e07-faculty-protected-delete-1366.png) · [sonra](05_Dynamic_Testing/Evidence/UI31/chromium-light/chromium-e07-faculty-protected-delete-1366.png).
- **e07-groups**: [önce](05_Dynamic_Testing/Evidence/Stage3/Screens-Release/chromium-e07-groups-1366.png) · [sonra](05_Dynamic_Testing/Evidence/UI31/chromium-light/chromium-e07-groups-1366.png).
- **e07-index**: [önce](05_Dynamic_Testing/Evidence/Stage3/Screens-Release/chromium-e07-index-1366.png) · [sonra](05_Dynamic_Testing/Evidence/UI31/chromium-light/chromium-e07-index-1366.png).
- **e07-reservations**: [önce](05_Dynamic_Testing/Evidence/Stage3/Screens-Release/chromium-e07-reservations-1366.png) · [sonra](05_Dynamic_Testing/Evidence/UI31/chromium-light/chromium-e07-reservations-1366.png).
- **e07-room-add**: [önce](05_Dynamic_Testing/Evidence/Stage3/Screens-Release/chromium-e07-room-add-1366.png) · [sonra](05_Dynamic_Testing/Evidence/UI31/chromium-light/chromium-e07-room-add-1366.png).
- **e07-room-edit**: [önce](05_Dynamic_Testing/Evidence/Stage3/Screens-Release/chromium-e07-room-edit-1366.png) · [sonra](05_Dynamic_Testing/Evidence/UI31/chromium-light/chromium-e07-room-edit-1366.png).
- **e07-rooms**: [önce](05_Dynamic_Testing/Evidence/Stage3/Screens-Release/chromium-e07-rooms-1366.png) · [sonra](05_Dynamic_Testing/Evidence/UI31/chromium-light/chromium-e07-rooms-1366.png).
- **error-403**: [güncel görünüm](05_Dynamic_Testing/Evidence/UI31/chromium-light/chromium-error-403-1366.png); bu durum için eşleşen eski görüntü yok.
- **error-404**: [güncel görünüm](05_Dynamic_Testing/Evidence/UI31/chromium-light/chromium-error-404-1366.png); bu durum için eşleşen eski görüntü yok.
- **preview-403_csrf**: [güncel görünüm](05_Dynamic_Testing/Evidence/UI31/chromium-light/chromium-preview-403_csrf-1366.png); bu durum için eşleşen eski görüntü yok.
- **preview-500**: [güncel görünüm](05_Dynamic_Testing/Evidence/UI31/chromium-light/chromium-preview-500-1366.png); bu durum için eşleşen eski görüntü yok.
- **profile-academic**: [önce](05_Dynamic_Testing/Evidence/Stage3/Screens-Release/chromium-profile-academic-1366.png) · [sonra](05_Dynamic_Testing/Evidence/UI31/chromium-light/chromium-profile-academic-1366.png).
- **profile-admin**: [önce](05_Dynamic_Testing/Evidence/Stage3/Screens-Release/chromium-profile-admin-1366.png) · [sonra](05_Dynamic_Testing/Evidence/UI31/chromium-light/chromium-profile-admin-1366.png).
- **profile-student**: [önce](05_Dynamic_Testing/Evidence/Stage3/Screens-Release/chromium-profile-student-1366.png) · [sonra](05_Dynamic_Testing/Evidence/UI31/chromium-light/chromium-profile-student-1366.png).
- **state-busy-calendar**: [güncel görünüm](05_Dynamic_Testing/Evidence/UI31/chromium-light/chromium-state-busy-calendar-1366.png); bu durum için eşleşen eski görüntü yok.
- **state-closed-room**: [güncel görünüm](05_Dynamic_Testing/Evidence/UI31/chromium-light/chromium-state-closed-room-1366.png); bu durum için eşleşen eski görüntü yok.
- **state-login-error**: [güncel görünüm](05_Dynamic_Testing/Evidence/UI31/chromium-light/chromium-state-login-error-1366.png); bu durum için eşleşen eski görüntü yok.
- **state-reservation-long-name**: [güncel görünüm](05_Dynamic_Testing/Evidence/UI31/chromium-light/chromium-state-reservation-long-name-1366.png); bu durum için eşleşen eski görüntü yok.
- **verification-confirm**: [güncel görünüm](05_Dynamic_Testing/Evidence/UI31/chromium-light/chromium-verification-confirm-1366.png); bu durum için eşleşen eski görüntü yok.
- **verification-invalid**: [güncel görünüm](05_Dynamic_Testing/Evidence/UI31/chromium-light/chromium-verification-invalid-1366.png); bu durum için eşleşen eski görüntü yok.
- **verification-success**: [güncel görünüm](05_Dynamic_Testing/Evidence/UI31/chromium-light/chromium-verification-success-1366.png); bu durum için eşleşen eski görüntü yok.
- **verification-waiting**: [güncel görünüm](05_Dynamic_Testing/Evidence/UI31/chromium-light/chromium-verification-waiting-1366.png); bu durum için eşleşen eski görüntü yok.

## Tarayıcı ve durum kapsamı

[Chrome açık](05_Dynamic_Testing/Evidence/UI31/chromium-light/), [Chrome koyu OS tercihi](05_Dynamic_Testing/Evidence/UI31/chromium-dark/), [Firefox açık](05_Dynamic_Testing/Evidence/UI31/firefox-light/), [Firefox koyu OS tercihi](05_Dynamic_Testing/Evidence/UI31/firefox-dark/). Chrome testleri Google Chrome for Testing / Chromium 159.0.8154.6; Firefox 159.0 ile yapıldı.

Normal ekranlar, boş geçmişler, dolu takvim, kapalı oda, uzun kullanıcı adı, hatalı giriş, e-posta doğrulama bekleme/onay/başarı ve geçersiz bağlantı görüntüleri kaydedildi. 403 ve 404 gerçek sunucu yanıtlarıdır. `preview-500` ve `preview-403_csrf` görüntüleri aynı Django şablonlarının tarayıcıda kontrollü önizlemesidir; üretimde hata oluşmuş gibi sunulmaz. Gerçek CSRF reddi backend testlerinde doğrulanır. Teknik yığın kullanıcı sayfasına basılmaz.

Görsel inceleme yalnızca HTTP yanıtlarına dayanmaz: ekran görüntüleri açılarak masaüstü hiyerarşisi, mobil sıralama, alan kesilmesi, renkler, boş durumlar ve form okunabilirliği incelendi; yukarıdaki düzeltmeler bu incelemeden çıktı. Otomatik kontroller sayfa taşmasını, kullanıcı form etiketlerini, yinelenen kimlikleri, açık renk şemasını, ortak birincil rengi, yönetici form sınırlarını, klavye odağını ve temel işlevleri denetler. Bu çalışma kapsamlı WCAG sertifikasyonu veya gerçek katılımcılı kullanılabilirlik testi değildir.

## Gerçek test sonuçları

- PostgreSQL: **184 test / 181 başarılı / 3 kapsam dışı atlandı**. Mevcut 180 başarılı test korunur; bir yeni teknik bakım yetki testi vardır. [Ham kayıt](05_Dynamic_Testing/Evidence/UI31/postgres.txt).
- SQLite başlangıç regresyonu: 183 test / 167 başarılı / 16 atlandı (PostgreSQL'e özel ve kapsam dışı testler). [Kayıt](05_Dynamic_Testing/Evidence/UI31/sqlite.txt).
- Son salt okunur yönetim metni değişikliğinden sonra PostgreSQL hesap testleri: **7/7 başarılı**. [Kayıt](05_Dynamic_Testing/Evidence/UI31/account-presentation.txt).
- Chrome/Firefox × açık/koyu OS tercihi: her koşuda **19/19 başarılı**. `*-light.txt`, `*-dark.txt` kayıtları korunur. Görsel düzeltmelerden sonra etkilenen takvim, hata durumu ve bütün ekran testleri ayrıca hedefli çalıştırılır; bunlar yeni bağımsız test sayısı olarak toplanmaz.
- İlk yeni hata şablonu önizleme testinde Playwright callback parametresi yanlış yorumlandı; bu test düzeneği hatası düzeltildi. İlk başarısız kayıtlar `*-initial-preview-error.txt/json` altında saklanır. Son 403 görüntüsünde URL ters çözümlemesi ve gerçek 403 durum kodu kontrolü kullanılır.
- Yerel sentetik demo: 4 rol/durum, **0 JavaScript hatası / 0 HTTP hata yanıtı**. [Kayıt](05_Dynamic_Testing/Evidence/UI31/Demo/smoke.json).

Performans testi yeniden çalıştırılmadı; işlevsel olmayan görsel değişiklik için eski yük ölçümleriyle yeni bir ölçüm iddiası oluşturulmadı. Gerçek posta teslimi, insan onayı veya ekip katkısı uydurulmadı.

## Yerel inceleme

Uygulama: <http://127.0.0.1:8000/>. Mevcut sentetik demo verisi korunur. Kimlik bilgileri Git'e eklenmez; mevcut özel yerel demo kaydında tutulur (`/private/tmp/faculty-audit/stage3-demo-credentials.json`).

```sh
DJANGO_DEBUG=1 STUDENT_EMAIL_DOMAIN=students.example.test \
SQLITE_PATH=/private/tmp/faculty-stage3-demo.sqlite3 \
EMAIL_FILE_PATH=/private/tmp/faculty-stage3-mail \
.venv314/bin/python 03_Application/src/manage.py runserver 127.0.0.1:8000 --noreload
```

Bu komut bu oturumda hazırlanmış yerel demo veritabanını kullanır; yeni kurulum için README'deki migration/kurulum adımları geçerlidir. Gerçek e-posta servisi gerektirmez. Manuel tasarım kabulü verilmeden push veya merge yapılmayacaktır.

Son hedefli kayıtlar: `*-final.txt` (takvim/durum/ekranlar), `*-field-bounds.txt` (kart içinde form alanları), `*-admin-labels.txt` (gerçek akademisyen ekleme şablonu), `*-verification-final.txt` (geçersiz bağlantı dahil). Hepsi aynı kanıt klasöründedir. Başarılı testler yalnızca yeni görsel düzeltmenin etkilediği yerlerde tekrarlandı. Native tarih/saat alanlarının iç biçimi tarayıcı/işletim sistemi diline bağlıdır; başsız Firefox ortamında bazı alanlarda AM/PM veya ay/gün yer tutucusu görülebilir. Uygulama başlıkları, durumlar ve özetler Türkçedir; native denetimlerin hedef kullanıcının Türkçe tarayıcısındaki görünümü manuel kabulde ayrıca değerlendirilebilir.

Yerel kod commitleri: `4db02e2` (teknik bakım yetkisi), `4870c93` (ortak tasarım sistemi ve tarayıcı regresyonları). Kanıtlar ve bu rapor ayrıca commitlenir; eski kayıtların geçmişi korunur.

## Aşama 3.2 — Doğal sunum ve son düzenlemeler

10.12.2026. Yedek: `backup/asama32-oncesi-20261210`. Mevcut palet ve altyapı korunur. Kurgusal 9 hesap, 3 doğrulanmış fakülte adı, farklı kapasitede 6 oda (biri kapalı), 4 rezervasyon ve bekleyen/onaylı/reddedilmiş toplam 4 randevu oluşturulur. Gerçek ve kurgusal kayıtların ayrımı, güvenli tekrar çalıştırma ve komutlar [DEMO_DATA.md](DEMO_DATA.md) içindedir.

Üst çubuk e-posta yerine ad-soyad ve iki baş harf gösterir; adsız mevcut hesaplara “Hesabım” yedeği verilir. E-posta Hesabım ekranında korunur. Ortak alt bilgi sadeleştirildi; resmî hizmet olmadığı açıklaması korundu. Yaklaşan öğrenci işlemleri kota kartından önce gelir. Kart başlıkları ve profil simgeleri güçlendirildi, kart boşluğu azaltıldı. Akademisyenin bugünkü/yaklaşan görüşmeleri başlangıçta açık gösterilir. Yönetici sayısal istatistikleri belirginleştirildi; submit düğmelerinin mevcut POST adları/izin koşulları korunarak metinleri sadeleştirildi.

[Güncel kanıtlar](05_Dynamic_Testing/Evidence/UI32/): Chrome ve Firefox, 1366×768 ve 390×768, üç rolün toplam 36 gerçek ekran görüntüsü. Öğrenci oda/akademisyen listeleri, geçmişler, hesap; akademisyen paneli; yönetici özet/kullanıcı/oda listeleri. Görüntüler açılarak isimler, hizalama, metin, boşluk ve mobil düzen incelendi. Eski UI31 kanıtları korunur.

- [Öğrenci](05_Dynamic_Testing/Evidence/UI32/chromium-student-0-1366.png)
- [Akademisyen](05_Dynamic_Testing/Evidence/UI32/chromium-academic-0-1366.png)
- [Yönetici](05_Dynamic_Testing/Evidence/UI32/firefox-admin-0-1366.png)
- [Mobil akademisyen listesi](05_Dynamic_Testing/Evidence/UI32/firefox-student-1-390.png)

Testler: seed güvenliği/tekrar çalıştırma 3/3, hesap regresyonu 7/7. Chrome mevcut 19 testte 18 başarılı; adsız hesapta iki “Hesabım” bağlantısı seçici çakışması düzeltildi ve etkilenen mobil profil/şifre testi ayrıca başarılı çalıştı (`profile-final.txt`). Testler silinmedi veya gevşetilmedi. İlk seed geliştirmesindeki yanlış ilişki alanı `block__academic` ile düzeltildi. Yerel komut iki defa başarıyla çalıştı. Son gerçek demo tarayıcı kontrolü taşma, başlıkta e-posta ve JavaScript hatası denetler (`visual-smoke.json`). İş servisleri, modeller ve migration'lar değişmedi; önceki 181 PostgreSQL başarılı test kanıtı korunur, bu kapsamda tam PostgreSQL/performance döngüsü tekrarlanmadı. İnsan tasarım kabulü beklenir; push/merge yok.

## Aşama 3.3 — Hedefli kullanılabilirlik düzeltmeleri

10.12.2026 · Dal: `dilara/proje-iyilestirme` · Yerel yedek: `backup/asama33-oncesi-20261210`.

Avatar, `user_avatar.html` üzerinden üst bar, sol menü ve Hesabım'da ortaklaştırıldı. Sol menüde ad-soyad/rol özeti eklendi; e-posta ana kimlik değildir. Teknik kullanıcı adları ve kimlik doğrulama alanları veritabanında korunur. Yönetici kullanıcı listesinin ilk sütunu ad-soyad, e-posta sonraki sütundur. Rezervasyon listesi ve salt okunur öğrenci alanı ad-soyad gösterir. `User.__str__` yalnız sunum metnini değiştirir; Django seçim etiketleri, ilişkili kayıtlar ve diğer nesne başlıklarında da kullanıcı adı yerine ad-soyad (adsız hesapta e-posta) görünür. Şema, parola, rol veya giriş alanı değişmedi; `makemigrations --check --dry-run` değişiklik bulmadı.

Akademisyen aynı yetkili panel görünümünün `?section=overview/office/pending/history` sunum bölümleri arasında yan menüden geçer. Yeni backend özellik/endpoint eklenmedi. Genel bakışta bugünkü ve yaklaşan onaylı görüşmelerin kısa açılır özetleri ve bekleyen talep sayısı vardır. Ofis saati yönetimi, bekleyen talepler ve geçmiş aynı anda gösterilmez. Hesabım mevcut ekranında kalır. Ekleme, düzenleme, kaldırma, onay ve ret mevcut POST/CSRF/servis akışlarını kullanır. Başarı sonrası mevcut genel bakış yönlendirmesi korunur; kullanıcı ilgili bölümü menüden açabilir.

Yönetici filtre bloğu “Filtreler” olarak adlandırıldı. Fakülte/tarih/durum seçenekleri açık renk kartlarda gruplanır. “Kayıt sayılarını göster/gizle” ve “Filtreleri temizle” bağlantıları Django'nun aynı sorgu bağlantılarını kullanır; filtre veya izin mantığı değiştirilmedi. Mobilde kartlar alt alta, tablolar kendi alanlarında yatay kaydırılır.

Değişen kaynaklar: `templates/user_avatar.html`, `academic_navigation.html`, `academic_panel.html`, `app_navigation.html`, `app_topbar.html`, `accounts/profile.html`, `admin/change_list.html`; `static/campus.css`, `campus-admin.css`; `apps/accounts/admin.py`, `models.py` (yalnız metin gösterimi); `apps/rooms/admin.py`; `apps/appointments/browser_tests.py`, `test_ui_sections.py`. Bu rapor, AI günlüğü ve UI33 kanıtları da güncellendi. Servisler, migration'lar, demo komutu/verileri ve güvenlik katmanı değişmedi.

### Güncel görseller

[UI33 kanıt klasörü](05_Dynamic_Testing/Evidence/UI33/) eski kanıtlardan ayrıdır. Chrome ve Firefox'ta 1366×768 ile 390×768 boyutlarında üç rol ve akademisyenin dört bölümü için 56 tam sayfa görüntü kaydedildi. Gerçek kullanıcı girişleri, yatay taşma, üst kimlikte e-posta bulunmaması ve JavaScript hataları denetlendi. Görüntüler açılarak özet/ayrı bölümler, avatar tutarlılığı, ad-soyad sütunları ve filtre kartları incelendi.

- [Akademisyen genel bakış](05_Dynamic_Testing/Evidence/UI33/chromium-academic-0-1366.png)
- [Ofis saatleri](05_Dynamic_Testing/Evidence/UI33/chromium-academic-1-1366.png)
- [Bekleyen talepler](05_Dynamic_Testing/Evidence/UI33/chromium-academic-2-1366.png)
- [Randevu geçmişi](05_Dynamic_Testing/Evidence/UI33/chromium-academic-3-1366.png)
- [Mobil Hesabım](05_Dynamic_Testing/Evidence/UI33/firefox-academic-4-390.png)
- [Yönetici rezervasyonlar ve filtreler](05_Dynamic_Testing/Evidence/UI33/chromium-admin-3-1366.png)
- [Mobil filtreler](05_Dynamic_Testing/Evidence/UI33/firefox-admin-3-390.png)
- [Kullanıcı listesi](05_Dynamic_Testing/Evidence/UI33/chromium-admin-1-1366.png)

### Doğrulama

İki yeni sunum testi bölümlerin ayrılmasını, ad-soyad gösterimini ve durum filtresi/temizleme bağlantısını doğrular. İlk fixture denemesinde iki boş e-postanın unique kısıtı tarafından reddedilmesi düzeltildi; sonraki deneme seçim etiketinde kalan kullanıcı adını yakaladı. Bu bulgu sunum düzeltmesiyle giderildi; kısıt veya test gevşetilmedi. İlk başarısız kayıtlar `targeted-initial-*.txt` içinde korunur. Yeni iki test ve mevcut yedi hesap testi birlikte **9/9 başarılı** (`targeted.txt`). Mevcut onay/ret tarayıcı senaryoları yeni menü navigasyonuyla aynı işlemleri doğrular; test kaldırılmadı.

Uygulama <http://127.0.0.1:8000/> adresinde mevcut Aşama 3.2 kurgusal veritabanıyla çalışır; giriş/çalıştırma ayrıntıları [DEMO_DATA.md](DEMO_DATA.md) içinde korunur. Kullanıcının mevcut kayıtları ve kararları değiştirilmedi. Yeni performans veya katılımcılı kullanılabilirlik testi iddia edilmez. Manuel kabul beklenir; push/merge yapılmaz.

Son sonuçlar: SQLite genel regresyon **187 test / 171 başarılı / 16 beklenen atlama** (`backend.txt`; 13 PostgreSQL eş zamanlılık testi ve 3 kapsam dışı test). Yeni iki sunum testiyle yedi hesap testinin hedefli koşusu **9/9** (`targeted.txt`); bunlar genel koşuyla toplanmaz. Chrome uçtan uca **19/19** (`browser.txt`). Chrome/Firefox gerçek yerel demo kontrolü **56 görüntü / 0 JavaScript hatası**, üç rol girişi ve taşma kontrolü başarılı (`visual-smoke.json`). Son `User.__str__` düzeltmesi hedefli hesap/sunum testleri ve yeni yerel tarayıcı koşusunda doğrulandı. PostgreSQL ve performans testleri bu sunum değişikliği için tekrarlanmadı; önceki kanıtlar korundu.

## Yönetici listeleri — Birlikte uygulanan üst filtre formu

10.12.2026 · Yedek: `backup/yonetim-filtre-oncesi-20261210`.

Eski Django filtre listesi rezervasyon, kullanıcı, oda ve fakülte listelerinden kaldırıldı. Aynı `ListControlsMixin` ve şablon bütün bu listelerde üstte tek bir GET formu üretir. Seçimler otomatik gönderilmez: “Filtrele” bütün alanları birlikte uygular; “Temizle” sorgusuz liste adresini açar. Arama/filtre değerleri sorgu dizesinden forma geri yüklenir; Django ChangeList sıralama, sorgu filtreleme, izinler ve sayfalama işini sürdürür. Akademisyen listesi kullanıcı listesindeki “Rol: Akademisyen” seçimiyle aynı tasarımı kullanır; ayrı bir yetki veya hesap oluşturma akışı eklenmedi.

Rezervasyon formu öğrenci ad-soyadı/oda adı araması, fakülte, başlangıç-bitiş tarihi ve durum içerir. Tarihler Türkiye saatindeki rezervasyon başlangıç gününü iki uç dahil sınırlar; bitiş tarihi rezervasyonun bitiş saatine uygulanmaz. Boş alanlar DB filtresine dönüşmez; geçersiz tarih/seçimler alan hatası gösterir, geçerli alanlar korunur. Teknik ID, eski tarih navigasyonu ve kayıt sayılarını göster/gizle kaldırıldı. Durumlar metinli renkli etiket, kayıt erişimi “Detay” bağlantısı oldu. Sayılar “4 rezervasyon”, “9 kullanıcı” gibi tekil birim adıyla yazılır. Sayfa başına 25 kayıt ve sonraki sayfa bağlantılarında arama/filtre parametreleri korunur. Yeni sorgu altyapısı/servis/veritabanı şeması eklenmedi.

Kaynaklar: `apps/rooms/admin_lists.py`, `rooms/admin.py`, `accounts/admin.py`; ortak `admin/change_list.html`, `admin/pagination.html`, `campus-admin.css`; `rooms/test_admin_lists.py`, `appointments/browser_tests.py`, `appointments/test_ui_sections.py`. Mevcut ekran testindeki “Filtreleri temizle” beklentisi yeni “Temizle” metnine uyarlandı.

Kanıtlar [AdminFilters](05_Dynamic_Testing/Evidence/AdminFilters/) klasöründe. [Önceki alt filtreler](05_Dynamic_Testing/Evidence/UI33/chromium-admin-3-1366.png), [güncel rezervasyon listesi](05_Dynamic_Testing/Evidence/AdminFilters/chromium-admin-0-1366.png), [mobil](05_Dynamic_Testing/Evidence/AdminFilters/firefox-admin-0-390.png), [kullanıcılar](05_Dynamic_Testing/Evidence/AdminFilters/chromium-admin-1-1366.png), [odalar](05_Dynamic_Testing/Evidence/AdminFilters/chromium-admin-2-1366.png), [fakülteler](05_Dynamic_Testing/Evidence/AdminFilters/chromium-admin-3-1366.png), [akademisyen rol filtresi](05_Dynamic_Testing/Evidence/AdminFilters/chromium-admin-4-1366.png). Gerçek ekran görüntüleri açılarak kontrol edildi; Temizle bağlantısındaki yerel Django renk çakışması giderildi, form masaüstünde kompakt tek satıra sığdırıldı. Mobilde alanlar alt alta gelir; tablo kendi alanında kayar.

Hedefli Django koşusu **13/13 başarılı**: birleşik filtreler, tam ad/oda araması, tarih dahil/dış sınırlar, boş/geçersiz alanlar, 31 kayıtla sayfalama, diğer listelerin aramaları ve öğrencinin 403 erişimi; ayrıca önceki hesap/sunum testleri. İlk koşu boş filtre parametrelerinin yanlış uygulanmasını yakaladı; form metaclass'ının kaynak alan sözlüğünü değiştirmesi düzeltilerek giderildi. İlk kayıt saklandı. Chrome ve Firefox'ta yeni etkileşim testi **1/1 başarılı**: seçim sırasında URL değişmez, tek gönderimde sonuçlar gelir, yenilemede seçimler korunur, Detay açılır, sıfır sonuç ve Temizle çalışır (`chromium-final.txt`, `firefox-final.txt`). İlk tarayıcı kayıtları düzeltme öncesi yeni test hatasını içerir; gizlenmez. Yerel ilk görsel koşu sunucu yeniden başlatıldığı için bağlantı reddi aldı; final koşu ayrı kaydedildi. Eski kanıtlar korunur. PostgreSQL yük/eş zamanlılık döngüleri bu değişiklik için tekrarlanmadı. Manuel inceleme adresi: <http://127.0.0.1:8000/yonetim/rooms/reservation/>. Push/merge yok.

Son kanıt özeti: yeni test eklenmiş ilk Chrome toplu koşusunda 20 testin mevcut 19'u geçti; yalnız yeni filtre testinin boş alan/sıfır sonuç adımı düzeltme öncesi başarısızdı (`chrome.txt`). Düzeltmeden sonra aynı yeni test Chrome'da ve Firefox'ta ayrı ayrı geçti; toplu koşu 20/20 geçmiş gibi sunulmaz. Yerel final görsel koşu **60 görüntü / 0 JavaScript hatası**, üç rolün girişleri ve 1366/390 px taşma denetimleri başarılı (`visual-smoke.json`). Kod commit'i: `fbe7cbe`. Eski UI31/UI32/UI33 kanıtları korunur.
