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
