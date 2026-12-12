> Güncel teslim notu: 12.12.2026 güncel durum: işverenlerin ortak nihai kararı Kabul. SRS v1.0, RR-01–RR-05 ve CR-03 onaylıdır. Bağımsız UAT 5 Pass / 0 Fail / 0 Blocked / 0 Not Run; yeniden değerlendirmede yeni bağımsız test yapılmadı. Gerçek Gmail teslimi, doğrulama ve öğrenci girişi teyit edildi; tekrar gönderim yapılmadı. PR #22 ve #23 main dalına birleştirildi. Main referansı cac06977943f95adf7e92ff0e5ab1191b9459ebc. Merge sonrası CI #54 başarılı (test, Chromium, Firefox). v1.1-teslim.2 bu main commit’ini gösterir. Bu belge düzeltmeleri ayrı PR ile sunulur; mevcut etiketler değişmez. Yeni nihai etiket ancak düzeltme PR’sinin merge işleminden sonra oluşturulabilir.
> Aşağıdaki önceki aşama ve inceleme kayıtları tarihseldir; eski bekleyen işlemler güncel yapılacaklar listesi değildir.

# PR #2 — Kod incelemesi

İnceleme tarihi: **11.12.2026 (Türkiye)**. PR: [Arayüz, hesap ve rezervasyon güncellemeleri](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/pull/2).

Kaynak `gelistirme/arayuz-ve-hesap-guncellemeleri` / `987ea969375b6756c5d0db76a120a15e1bd46766`; hedef `main` / `5927b26255672430cc3d2ff31dde4cd5c0c3e5b8`. GitHub API ve yerel uzak referansları aynı **52 dosya / 1542 ekleme / 184 silme** kapsamını doğruluyor. Dilara dalı inceleme başında `43ca87a` idi.

**Önerim: Request changes.** Kullanışlı arayüz ve hesap geliştirmeleri var; ancak ayrıcalıklı hesapların korunması ve akademisyen fakülte bütünlüğü kapanmadan onay önermiyorum. Yeni oluşturma kontrollerinin çalıştığını ayrıca doğruladım. İlk iki bulgu ana dalda da bulunan eksikleri gösterir; bunları Zeynep'in yeni getirdiği açıklar olarak sunmuyorum. Buna karşılık yeni yönetici türü ve sunulan hesap yönetimi bu eksiklerin yeniden değerlendirilmesini gerektiriyor. Nihai karar Dilara'ya aittir.

## Kapsam ve gereksinim temeli

İşverenin `Fakülte Çalışma Odası ve Akademisyen Randevu Sistem Gereksinimleri.docx` belgesindeki SRS v0.1, Tablo 2/5/6, FR-01–FR-17 ve ilgili kabul kuralları esas alındı. PR'nin kendi teslim listesi de v1.0 onayını bekleyen v0.1'i esas alıyor; bu PR içinde yeni işveren v1.0 onayı gösterilmiyor. Sonradan Dilara dalında onaylanan CR-03 e-posta doğrulaması ayrı bir sürüm/kapsam kararıdır: eski PR'nin kapalı varsayılanını geriye dönük olarak bu yeni gereksinimle “hata” saymadım. İki sürümün entegrasyon riski aşağıda ayrıca açıklanır.

- FR-01–FR-04: doğrudan kayıt, parola kuralı, hesap pasifliği ve giriş kilidi incelendi. Varsayılan akışta okul e-postasının uzantısı kontrol edilir; gerçek adres sahipliği doğrulanmaz. Bu ayrım v0.1'in kapsamıyla uyumludur.
- FR-05–FR-09 / BR-01–BR-06: slot, kota, iptal ve oda durum işlemleri incelendi. Tablo 5 “Aktif”i **durumu aktif ve henüz başlamamış** diye tanımlar; `starts_at__gt=now` değişikliği BR-06 için doğrudur. Bu kota, başlamış rezervasyonun fiziksel doluluğunu kaldırmaz: slot kayıtları ve arşivleme için bitiş kontrolü korunur.
- FR-10–FR-13 / BR-07: bekleyen/geçmiş talep ayrımı, onaylı randevunun iptali ve dilimin tekrar açılması incelendi; PR ilgili regresyon senaryosu ekliyor. Ofis saati/randevu servisleri bu PR'de yeniden yazılmıyor.
- FR-14–FR-17 / UC-05: oda kapatmada iptal sayılı önizleme ve POST onayı iyi bir geliştirme. Kapatma/yeniden açma/arşivleme mevcut servisleri kullanıyor. Fakülte, yetki ve kullanıcı yönetimi eksikleri R1/R2'de.
- NFR güvenlik/kullanılabilirlik boyutları değerlendirildi; yeni yük testi, kalıcılık deneyi veya beş kişilik kullanılabilirlik testi yapılmış sayılmadı. PR'nin bağımsız kabul formu açıkça “Yürütülmedi” diyor; olumlu ve dürüst bir kayıt.

## Doğrulanmış bulgular

Satırlar PR'nin **yeni tarafındaki dosya satırlarıdır (RIGHT)**; birleşik diff'in sıra numarası değildir. Linkler PR diff'ine gider. R1/R2'nin kapsam sınırlarını yorum yazarken de koruyun.

### R1 — Süper kullanıcı koruması yalnız yeni hesap oluşturmayı kapsıyor

**Dosya/satır:** [03_Application/src/apps/accounts/admin.py:58](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/pull/2/files#diff-838281d21d744ddbf1c90e5183792d60f6f8a0274df49be31d0de8f08f1c0617R58)  
**Önem:** P1 — yüksek

`save_model` içindeki `not change` kontrolü yeni yönetici oluşturmayı gerçekten engelliyor. Fakat `is_staff=True` ve `accounts.change_user` izni olan, süper kullanıcı olmayan bir yönetici mevcut süper kullanıcının Django parola değiştirme URL'sine POST edebiliyor. İzole denemede yanıt **302**, hedef süper kullanıcının yeni parolası geçerli oldu. Bu yol `UserAdmin.user_change_password` üzerinden geçtiği için yalnız `save_model` içine mevcut hesap kontrolü eklemek de yeterli olmaz. Normal öğrenciyle veya izinsiz hesapla çalıştığı iddia edilmiyor.

**Köken:** mevcut `main`de de ayrıcalıklı hedef kontrolü yok; bu PR'nin yeni eklediği anonim/öğrenci yetki yükseltmesi değildir. PR'nin yeni süper kullanıcı oluşturma kontrolü, mevcut süper kullanıcıların korunduğunu kanıtlamaz.

**Çözüm:** Süper kullanıcı hedeflerinde `has_change_permission` ve Django parola değiştirme yolu dahil ortak bir sunucu yetki kontrolü uygulayın. Aynı kontrolün pasifleştirme/toplu işlem yollarındaki etkisini de değerlendirin. Yetkili normal yöneticinin süper kullanıcının parolasını değiştiremediği negatif test ekleyin.

**GitHub yorum taslağı:**

> Yeni yönetici oluşturma kontrolü çalışıyor. Ama kullanıcı düzenleme izni olan normal yönetici, mevcut süper kullanıcının parola ekranından şifreyi değiştirebiliyor. Bunu ayrı bir denemede doğruladım. Mevcut süper kullanıcıları da bu yollarda koruyabilir miyiz?

### R2 — Fakülte zorunluluğu oluşturma sonrasında korunmuyor

**Dosya/satır:** [03_Application/src/apps/accounts/admin.py:47](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/pull/2/files#diff-838281d21d744ddbf1c90e5183792d60f6f8a0274df49be31d0de8f08f1c0617R47)  
**Önem:** P2 — orta

`CampusAccountCreationForm.clean()` satır 32–33'te akademisyen için fakülteyi doğru biçimde zorunlu tutuyor. Bu kontrol yalnız `add_form`da. Mevcut akademisyenin düzenleme formuna `faculty=""` gönderildiğinde **302** alındı ve `faculty_id=None` kaydedildi. Fakülteye göre aramada bu akademisyen artık doğru fakülte altında bulunamıyor. Modelde `null=True/blank=True` tüm roller için gerektiğinden form düzeyinde role bağlı düzenleme kontrolü eksik.

**Köken:** düzenleme açıklığı ana dalda da mevcut; oluşturma kontrolünü eksik diye nitelemiyorum.

**Çözüm:** Oluşturma ve düzenleme için role bağlı aynı fakülte doğrulamasını kullanın; yönetici/öğrenci için mevcut opsiyonelliği koruyun. Akademisyenin fakültesini boşaltma isteğinin reddedildiğini ve mevcut değerin korunduğunu test edin.

**GitHub yorum taslağı:**

> Yeni akademisyen açarken fakülte kontrolü var, bu kısım doğru. Ancak hesabı düzenlerken fakülteyi boş bırakıp kaydedebildim. Aynı kontrolü düzenleme formuna da ekleyebilir miyiz?

### R3 — Doğrulama sırasında 15 dakikalık giriş kilidi kaldırılıyor

**Dosya/satır:** [03_Application/src/apps/accounts/forms.py:71](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/pull/2/files#diff-2e4fc6af79ee27ad4e738c62ae1b46173029203879808067607ef2608593eef6R71)  
**Önem:** P2 — orta, yalnız opsiyonel e-posta akışında

`EMAIL_ACCOUNT_FLOWS=1` ve mevcut etkin/doğrulanmamış öğrenci durumunda geçerli kayıt bağlantısı kullanıldığında `locked_until=None`, `failed_attempts=0` atanıyor. Gelecekte biten kilidi ve beş hatalı denemesi olan kurgusal hesapla geçerli imzalı doğrulama URL'sine POST yaptım: **302**, kilit temizlendi, sayaç sıfırlandı ve parola değişti. BR-08 doğrulamayı kilidi kaldıran bir istisna olarak tanımlamıyor.

Bu durum **varsayılan kapalı akışta çalışmıyor**; saldırganın imzalı bağlantısız hesap ele geçirdiği iddia edilmiyor. Mevcut doğrulanmamış hesap yolu kodda açıkça desteklendiği için bu dalın kuralı da korunmalı.

**Çözüm:** Adres doğrulama ve kimlik bilgisi oluşturmayı giriş kilidinden ayırın. Kilit süresini/sayacını doğrulama sebebiyle temizlemeyin; kilit bitmeden giriş yapılamadığını test edin. Kapsam dışı mod hiç sunulmayacaksa bu kodu ayrıca ayırmayı değerlendirin.

**GitHub yorum taslağı:**

> Bu kontrol yalnız e-posta akışı açıkken geçerli: kilitli ve doğrulanmamış hesap, bağlantıyla kayıt tamamlayınca 15 dakikalık kilidi hemen kaybediyor. Doğrulama sırasında kilit ve hatalı giriş sayacı korunabilir mi?

### R4 — Kapsam raporu üretiliyor, kapsam hedefi CI sonucuna bağlanmıyor

**Dosya/satır:** [.github/workflows/ci.yml:39](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/pull/2/files#diff-b803fcb7f17ed9235f1e5cb1fcd2f5d3b2838429d4368ae4c57ce4436577f03fR39)  
**Önem:** P2 — test güvencesi eksikliği

`apps.accounts`ın test komutuna eklenmesi doğru ve olumlu. Ancak `coverage json/html` yalnız rapor üretir; bu PR'deki `.coveragerc` içinde `fail_under` yok, workflow'da ayrı satır/dal eşik denetimi de yok. Böylece kapsam düşmesi tek başına işi kırmaz. Mevcut testlerin kapsamının düşük olduğunu ölçmeden iddia etmiyorum. Eksiklik, kalite eşiğinin otomatik korunmaması.

**Köken:** eşik kapısının yokluğu ana dalda da var; bu PR kapsam komutunu değiştirdiği için inceleme notudur. Dilara dalında ayrı satır/dal denetimi zaten mevcut.

**Çözüm:** Ders/teslimde kararlaştırılan satır ve dal hedeflerini CI içinde ayrı doğrulayın; yalnız toplam birleşik coverage yüzdesine güvenmeyin. Mevcut test komutunu ve artifact üretimini koruyun.

**GitHub yorum taslağı:**

> Hesap testlerini CI’a eklemen iyi olmuş. Burada kapsam raporu oluşuyor ama eşik kontrolü görünmüyor. Kapsam hedefin altına düştüğünde CI’ın da başarısız olmasını sağlayabilir miyiz?

## Önceden elle bakılan üç konuya net yanıt

- **CI test kapsamı:** `apps.accounts` dahil edilmiştir; “hesap testleri CI'da çalışmıyor” yorumu yanlış olur. Kapsam yüzdesiyle test senaryosu yeterliliği farklıdır. R4 eşik koruması, R1/R2/R3 ise eksik negatif senaryolar hakkındadır.
- **Akademisyen fakültesi:** yeni hesap oluştururken sunucuda kontrol var. Sorun, daha sonra düzenleme sırasında boşaltılabilmesi; R2 bununla sınırlıdır.
- **Süper kullanıcı:** normal yöneticinin yeni tam yetkili yönetici oluşturması `save_model` ile engelleniyor. Denemede **403**, yeni hesap yok. Süper kullanıcının yeni yönetici oluşturması için mevcut pozitif test de var. Öğrenciyle 302 alınması yetki aşımı değildir; admin giriş yönlendirmesidir. Ayrıcalıklı mevcut hesabın parolasına erişim ayrı bir negatif senaryodur ve R1'de doğrulanmıştır.

## Kapsam ve e-posta için karar gerektiren notlar

**C1 — doğrulama ve sıfırlama tek bayrağa bağlı.** `config/settings.py:52`, `config/urls.py:35–54`, `README.md:75`. Varsayılan kapalı olması orijinal v0.1 kapsam dışı kararıyla uyumlu. Fakat bu PR'nin bayrağını sonradan onaylanan yalnız doğrulama ihtiyacı için açmak, şifre sıfırlamayı da açar. Bu, ortak sürüme taşınırken alınacak kapsam kararıdır; kapalı özellikler açıkmış gibi hata yazılmamalı.

> Doğrulama ve şifre sıfırlama aynı ayarla açılıyor. Doğrulamayı ortak sürüme alırken kapsam dışındaki sıfırlamayı da açmamak için bunları ayırabilir miyiz?

**C2 — yönetici ile tam sistem yetkisi aynılaştırılmış.** `apps/accounts/admin.py:38–39`. Yeni yönetici seçimi `is_staff` ve `is_superuser`ı birlikte açıyor. Bunu yalnız süper kullanıcı başlatabiliyor; tek başına kanıtlanmış yetki atlama değil. FR-16 akademisyen oluşturmayı ister, her yeni yöneticinin bütün Django izinlerine sahip olması gerektiğini söylemez. Bu daha geniş yetki tercihi ekip/işveren kararı olarak açıkça onaylanmalı; aksi halde operasyonel yönetici rolüyle teknik süper kullanıcı ayrılmalı.

> Yönetici seçilince hesap doğrudan süper kullanıcı oluyor. Her yöneticinin tüm Django izinlerini alması özellikle isteniyor mu? Değilse normal yönetici yetkilerini ayrı tutalım.

**C3 — email_verified geçmiş veri kanıtı değildir.** `apps/accounts/models.py:12` ve `migrations/0003_user_email_verified.py:16` varsayılan `True` ekliyor. Orijinal doğrudan kayıt kapsamında bunun varlığı tek başına doğrulama zorunluluğu ihlali değil. Ancak bu alan eski kullanıcıların e-posta sahipliği gerçekten kontrol edildi diye yorumlanamaz. CR-03'e geçişte Dilara dalındaki veri geçişi/nonce/oturum güvenliği korunmalı.

## Güçlü taraflar

- Hesabım formu yalnız ad/soyad alanlarını kaydeder; gönderilen rol/e-posta gibi alanlar yetki yükseltmez. Mevcut şifre kontrolü, yeni şifre kuralı ve `update_session_auth_hash` kullanılmış. Başka oturumun geçersizleşmesi için test var.
- Oda kapatmada kaç gelecekteki rezervasyonun iptal edileceğinin gösterilmesi ve onay POST'u, UC-05'e somut katkı. CSRF korunuyor, servis çağrısı kullanılıyor.
- BR-06 kota düzeltmesi Tablo 5'e uyuyor. Başlamış kayıt kota dışına çıksa da oda slotunun dolu kalması ve aktif kullanımda arşivlemeyi engelleme korunmuş.
- Takvim kutusu seçilirken görüntülenen tarihin de forma kopyalanması gerçek bir kullanım hatasını gideriyor; bunun tarayıcı testi eklenmiş.
- Bekleyen/geçmiş randevular ayrılmış, onaylı randevunun iptaliyle müsaitliğin geri açılması regresyonla sınanmış.
- E-posta token imzası ve süre denetimi mevcut; kullanıldıktan sonra tekrar kayıt yolu engelleniyor. Django parola sıfırlama sınıfları ve mesajların hesap varlığını açığa çıkarmayan yaklaşımı olumlu. İmzalı token şifreli veri sanılmamalı; genel servis kötüye kullanım kontrolleri ayrıca değerlendirilebilir.
- Yeni ortak kayıt kartları, boş durum yönlendirmeleri, tarih başlıkları, rol kısayolları ve mobil Hesabım düzeni okunabilirliği artırıyor. Şablonlar otomatik escape, formlar CSRF kullanıyor; incelenen değişikliklerde yeni raw SQL veya `safe` ile kullanıcı girdisini HTML'e çevirme saptamadım.
- UAT ve NFR-04 kayıtları insan katılımı gerçekleşmiş gibi doldurulmamış; AI katkısı kaydedilmiş.

## Test ve inceleme sınırları

PR kodu `git archive` ile `/private/tmp/pr2-review` altında ayrı kopyada incelendi; çalışma dalı değiştirilmedi. Yeni kurgusal hesaplar yalnız `/private/tmp/pr2-probe.sqlite3` içinde oluşturuldu. Kaynaklara test/düzeltme eklenmedi; geçici dış deneme betikleriyle gözlemler alındı.

- PR kaynağında Ruff `--select E4,E7,E9,F`: **All checks passed!**
- `manage.py test apps.accounts apps.rooms apps.appointments --noinput`: **58 test, 57 başarılı / 1 PostgreSQL'e özel atlanan**, 12,225 saniye (yerel SQLite, Python 3.14/Django 5.2.20).
- Mevcut Chromium senaryoları: **10/10 başarılı**, 19,729 saniye. İçlerinde mobil profil/şifre ve tarih-saat seçimi de var.
- Ek izole HTTP denemeleri: normal yöneticiden yeni yönetici oluşturma **403 / oluşturulmadı**; akademisyen fakültesini boşaltma **302 / NULL**; normal yöneticiden mevcut süper kullanıcı parolası değiştirme **302 / parola değişti**; kilitli doğrulanmamış hesabın geçerli e-posta kaydı **302 / kilit NULL / sayaç 0**.
- PostgreSQL yarış testi bu incelemede yeniden yürütülmedi. 10 başarılı tarayıcı senaryosu, bütün ekran/çözünürlük/kontrastların manuel kabul edildiği anlamına gelmez. Kapsam yüzdesi, gerçek posta teslimi, yük performansı veya insan kullanılabilirlik sonucu uydurulmadı. Görsel tercihler, sonradan istenen Aşama 3.1/3.3 tasarımını bu eski PR'ye geriye dönük şart koşarak kusur sayılmadı.
- GitHub PR metadata ve diff dosyaları okundu. Bağlantı aracı 404 döndürdüğü için mevcut Git erişimi üzerinden salt okunur API kullanıldı. GitHub'a yorum, review veya başka yazma işlemi gönderilmedi.

## Dilara dalıyla uyumluluk

Aynı `main` tabanına göre PR'nin 52 dosyasının **41'i** Dilara dalında da değişmiş; bunların **38'inin son içeriği farklı**. Bu sayı otomatik merge çatışması sayısı değildir. Birleştirme denemesi yapılmadı. `987ea96`, Dilara dalının atası değildir; Dilara'nın sonraki commitlerinin PR #2'ye dahil olduğu söylenemez. Ancak Zeynep'in uygun geliştirmeleri `c961602` ve sonraki kontrollü entegrasyonlarda zaten uyarlanmıştır; bu PR'yi yeniden bütünüyle uygulamak tekrara/gerilemeye yol açabilir.

- **Accounts migration:** PR'nin `0003_user_email_verified.py` dosyası mevcut Dilara dalında **aynıdır**. Dilara'nın `0005_merge_account_histories.py` dosyası bu yaprakla kendi `0004` yaprağını zaten bağlıyor; `0006/0007` devamı var. “Şu anda çözülmemiş migration çakışması var” demek doğru olmaz. Eski `0003`ü yeniden üretmek, dosyaları silmek veya migration geri almak bu çözümü bozabilir.
- **Hesap/güvenlik:** eski `forms.py`, `models.py`, `views.py` kopyalanırsa Dilara'nın case-insensitive e-posta kısıtları, servis rol kontrolleri, doğrulama metaverisi ve oturum kuralları kaybolabilir. PR'deki `email_views.py` ile mevcut `verification.py` aynı akış değildir. Bu durum eski PR'nin bug'ı olarak değil entegrasyon riski olarak ele alınmalı.
- **İş kuralları:** kota satırı iki tarafta da aynı amacı taşır; eski `services.py`nin tamamıyla değiştirilmesi Dilara'nın ek transaction/yetki kontrollerini geri alır.
- **Arayüz:** PR'deki `workspace.css`, `profile.css`, `faculty-admin.css` Dilara'nın ortak token mimarisinde kaldırılmıştır. Doğrudan geri getirmek stil çakışması ve eski görünümü döndürür. Menü/şablonlarla birlikte değerlendirilmelidir.
- **Test/CI:** eski CI dosyasını kullanmak Dilara'nın kapsam eşiği denetimini kaldırır. İki tarafın testleri amaçlarına göre korunmalı; eski fixture varsayımları doğrulama kuralları gevşetilerek uyarlanmamalı.

Ortak değişip son içerikleri farklı olan dosyalar:

- `.github/workflows/ci.yml`
- `03_Application/src/apps/accounts/admin.py`
- `03_Application/src/apps/accounts/forms.py`
- `03_Application/src/apps/accounts/models.py`
- `03_Application/src/apps/accounts/profile.py`
- `03_Application/src/apps/accounts/tests.py`
- `03_Application/src/apps/accounts/views.py`
- `03_Application/src/apps/appointments/browser_tests.py`
- `03_Application/src/apps/appointments/tests.py`
- `03_Application/src/apps/appointments/views.py`
- `03_Application/src/apps/rooms/admin.py`
- `03_Application/src/apps/rooms/services.py`
- `03_Application/src/apps/rooms/test_booking_rules.py`
- `03_Application/src/apps/rooms/test_management.py`
- `03_Application/src/apps/rooms/tests.py`
- `03_Application/src/apps/rooms/views.py`
- `03_Application/src/config/settings.py`
- `03_Application/src/config/urls.py`
- `03_Application/src/static/campus.css`
- `03_Application/src/static/campus.js`
- `03_Application/src/templates/academic_panel.html`
- `03_Application/src/templates/academics.html`
- `03_Application/src/templates/accounts/profile.html`
- `03_Application/src/templates/appointment_form.html`
- `03_Application/src/templates/appointment_history.html`
- `03_Application/src/templates/auth.html`
- `03_Application/src/templates/availability.html`
- `03_Application/src/templates/base.html`
- `03_Application/src/templates/block_form.html`
- `03_Application/src/templates/faculty_admin_index.html`
- `03_Application/src/templates/faculty_filter.html`
- `03_Application/src/templates/history.html`
- `03_Application/src/templates/rooms.html`
- `03_Application/src/templates/schedule.html`
- `08_Final_Assessment/TEAM_HANDOFF.md`
- `AI_USAGE_LOG.md`
- `DELIVERABLE_CHECKLIST.md`
- `README.md`

## 52 dosyanın inceleme dökümü

Aşağıdaki döküm PR dosya listesini eksiksiz kapsar. “Ek bulgu yok” bütün olası durumların kanıtlandığı anlamına gelmez; yukarıdaki kapsam ve test sınırları geçerlidir. Aynı problemi birçok dosyada tekrar ayrı hata gibi saymadım.

- `.github/workflows/ci.yml` — Hesap testleri dahil edilmiş; R4 eşik kontrolü notu.
- `03_Application/src/apps/accounts/admin.py` — R1/R2; yeni yönetici oluşturma guardı olumlu, mevcut hedef/düzenleme yolları eksik.
- `03_Application/src/apps/accounts/email_views.py` — Token/süre/yinelenen kayıt/özellik bayrağı incelendi; R3 yolunu çağırıyor, varsayılan kapalı.
- `03_Application/src/apps/accounts/forms.py` — R3; profil/parola kuralları olumlu, opsiyonel kayıt kilidi sıfırlıyor.
- `03_Application/src/apps/accounts/migrations/0003_user_email_verified.py` — C3 ve migration entegrasyonu; True varsayılanı geçmiş doğrulama kanıtı değil.
- `03_Application/src/apps/accounts/models.py` — C3 ve migration entegrasyonu; True varsayılanı geçmiş doğrulama kanıtı değil.
- `03_Application/src/apps/accounts/profile.py` — Yalnız kendi ad/soyadı ve mevcut şifreli parola değişimi; oturum hash güncellemesi olumlu.
- `03_Application/src/apps/accounts/tests.py` — Test değişikliği incelendi; ilgili mevcut senaryolar çalıştırıldı. R1/R2/R3 negatif durumları bu pakette yok.
- `03_Application/src/apps/accounts/views.py` — Giriş kilidi ve doğrulama kontrolü incelendi; rol kısayolu yetki vermiyor.
- `03_Application/src/apps/appointments/browser_tests.py` — Test değişikliği incelendi; ilgili mevcut senaryolar çalıştırıldı. R1/R2/R3 negatif durumları bu pakette yok.
- `03_Application/src/apps/appointments/test_unit_rules.py` — Test değişikliği incelendi; ilgili mevcut senaryolar çalıştırıldı. R1/R2/R3 negatif durumları bu pakette yok.
- `03_Application/src/apps/appointments/tests.py` — Test değişikliği incelendi; ilgili mevcut senaryolar çalıştırıldı. R1/R2/R3 negatif durumları bu pakette yok.
- `03_Application/src/apps/appointments/views.py` — Bekleyen ve geçmiş sorgu kümeleri ayrılmış; sahip akademisyen filtresi korunuyor.
- `03_Application/src/apps/rooms/admin.py` — UC-05 kapatma önizlemesi ve servis çağrıları olumlu.
- `03_Application/src/apps/rooms/services.py` — Tablo 5/BR-06 ile uyumlu kota değişikliği; fiziksel slot doluluğu korunuyor.
- `03_Application/src/apps/rooms/test_booking_rules.py` — Test değişikliği incelendi; ilgili mevcut senaryolar çalıştırıldı. R1/R2/R3 negatif durumları bu pakette yok.
- `03_Application/src/apps/rooms/test_management.py` — Test değişikliği incelendi; ilgili mevcut senaryolar çalıştırıldı. R1/R2/R3 negatif durumları bu pakette yok.
- `03_Application/src/apps/rooms/tests.py` — Test değişikliği incelendi; ilgili mevcut senaryolar çalıştırıldı. R1/R2/R3 negatif durumları bu pakette yok.
- `03_Application/src/apps/rooms/views.py` — Takvim için benzersiz alan kimliği ve görüntülenen gün bağlamı olumlu.
- `03_Application/src/config/settings.py` — C1; opsiyonel doğrulama/sıfırlama tek bayrak, varsayılan kapalı; entegrasyon kararı gerekir.
- `03_Application/src/config/urls.py` — C1; opsiyonel doğrulama/sıfırlama tek bayrak, varsayılan kapalı; entegrasyon kararı gerekir.
- `03_Application/src/static/campus.css` — Yerleşim/duyarlı stiller incelendi; ortak Dilara temasıyla uyarlama gerekir. Ölçülmemiş kontrast hatası iddia edilmedi.
- `03_Application/src/static/campus.js` — Saat seçimine görüntülenen günün eklenmesi olumlu; regresyon tarayıcıda geçti.
- `03_Application/src/static/faculty-admin.css` — Yerleşim/duyarlı stiller incelendi; ortak Dilara temasıyla uyarlama gerekir. Ölçülmemiş kontrast hatası iddia edilmedi.
- `03_Application/src/static/profile.css` — Yerleşim/duyarlı stiller incelendi; ortak Dilara temasıyla uyarlama gerekir. Ölçülmemiş kontrast hatası iddia edilmedi.
- `03_Application/src/static/workspace.css` — Yerleşim/duyarlı stiller incelendi; ortak Dilara temasıyla uyarlama gerekir. Ölçülmemiş kontrast hatası iddia edilmedi.
- `03_Application/src/templates/academic_panel.html` — Statik şablon incelemesi; mevcut POST/CSRF ve veri gösterimi korunuyor, ayrı doğrulanmış kusur eklenmedi.
- `03_Application/src/templates/academics.html` — Statik şablon incelemesi; mevcut POST/CSRF ve veri gösterimi korunuyor, ayrı doğrulanmış kusur eklenmedi.
- `03_Application/src/templates/accounts/account_form.html` — Statik şablon incelemesi; mevcut POST/CSRF ve veri gösterimi korunuyor, ayrı doğrulanmış kusur eklenmedi.
- `03_Application/src/templates/accounts/account_notice.html` — Statik şablon incelemesi; mevcut POST/CSRF ve veri gösterimi korunuyor, ayrı doğrulanmış kusur eklenmedi.
- `03_Application/src/templates/accounts/password_reset_email.txt` — Belge beyanları incelendi; eski ölçümler yeni değişikliklerin kanıtı diye sunulmuyor, insan onayları bekliyor.
- `03_Application/src/templates/accounts/password_reset_subject.txt` — Belge beyanları incelendi; eski ölçümler yeni değişikliklerin kanıtı diye sunulmuyor, insan onayları bekliyor.
- `03_Application/src/templates/accounts/profile.html` — Statik şablon incelemesi; mevcut POST/CSRF ve veri gösterimi korunuyor, ayrı doğrulanmış kusur eklenmedi.
- `03_Application/src/templates/accounts/verification_invalid.html` — Statik şablon incelemesi; mevcut POST/CSRF ve veri gösterimi korunuyor, ayrı doğrulanmış kusur eklenmedi.
- `03_Application/src/templates/admin/confirm_room_close.html` — Statik şablon incelemesi; mevcut POST/CSRF ve veri gösterimi korunuyor, ayrı doğrulanmış kusur eklenmedi.
- `03_Application/src/templates/appointment_entry.html` — Statik şablon incelemesi; mevcut POST/CSRF ve veri gösterimi korunuyor, ayrı doğrulanmış kusur eklenmedi.
- `03_Application/src/templates/appointment_form.html` — Statik şablon incelemesi; mevcut POST/CSRF ve veri gösterimi korunuyor, ayrı doğrulanmış kusur eklenmedi.
- `03_Application/src/templates/appointment_history.html` — Statik şablon incelemesi; mevcut POST/CSRF ve veri gösterimi korunuyor, ayrı doğrulanmış kusur eklenmedi.
- `03_Application/src/templates/auth.html` — Statik şablon incelemesi; mevcut POST/CSRF ve veri gösterimi korunuyor, ayrı doğrulanmış kusur eklenmedi.
- `03_Application/src/templates/availability.html` — Statik şablon incelemesi; mevcut POST/CSRF ve veri gösterimi korunuyor, ayrı doğrulanmış kusur eklenmedi.
- `03_Application/src/templates/base.html` — Statik şablon incelemesi; mevcut POST/CSRF ve veri gösterimi korunuyor, ayrı doğrulanmış kusur eklenmedi.
- `03_Application/src/templates/block_form.html` — Statik şablon incelemesi; mevcut POST/CSRF ve veri gösterimi korunuyor, ayrı doğrulanmış kusur eklenmedi.
- `03_Application/src/templates/faculty_admin_index.html` — Statik şablon incelemesi; mevcut POST/CSRF ve veri gösterimi korunuyor, ayrı doğrulanmış kusur eklenmedi.
- `03_Application/src/templates/faculty_filter.html` — Statik şablon incelemesi; mevcut POST/CSRF ve veri gösterimi korunuyor, ayrı doğrulanmış kusur eklenmedi.
- `03_Application/src/templates/history.html` — Statik şablon incelemesi; mevcut POST/CSRF ve veri gösterimi korunuyor, ayrı doğrulanmış kusur eklenmedi.
- `03_Application/src/templates/rooms.html` — Statik şablon incelemesi; mevcut POST/CSRF ve veri gösterimi korunuyor, ayrı doğrulanmış kusur eklenmedi.
- `03_Application/src/templates/schedule.html` — Statik şablon incelemesi; mevcut POST/CSRF ve veri gösterimi korunuyor, ayrı doğrulanmış kusur eklenmedi.
- `06_Validation/DEGERLENDIRME_KAYDI.md` — Belge beyanları incelendi; eski ölçümler yeni değişikliklerin kanıtı diye sunulmuyor, insan onayları bekliyor.
- `08_Final_Assessment/TEAM_HANDOFF.md` — Belge beyanları incelendi; eski ölçümler yeni değişikliklerin kanıtı diye sunulmuyor, insan onayları bekliyor.
- `AI_USAGE_LOG.md` — Belge beyanları incelendi; eski ölçümler yeni değişikliklerin kanıtı diye sunulmuyor, insan onayları bekliyor.
- `DELIVERABLE_CHECKLIST.md` — Belge beyanları incelendi; eski ölçümler yeni değişikliklerin kanıtı diye sunulmuyor, insan onayları bekliyor.
- `README.md` — Belge beyanları incelendi; eski ölçümler yeni değişikliklerin kanıtı diye sunulmuyor, insan onayları bekliyor.

## PR için karar ve kısa genel yorum

**Request changes** öneriyorum. R1/R2'nin ana daldan devralınmış olması belirtilerek hedefli düzeltme istenmeli; yeni kodun her şeyi bozduğu izlenimi verilmemeli. R3 yalnız opsiyonel e-posta akışı tutulacaksa çözülmeli. R4 mevcut kalite hedefinin otomatik korunması için istenmeli. C1/C2 kapsam kararları açıkça netleşmeli. Bunlar kapatıldıktan sonra kalan arayüz/profil/kota değişiklikleri onaya uygun bir temel sunuyor. Hedef dalın ortak teslim sürümüne göre yeniden belirlenmesi de ekip kararıdır; bu rapor merge önerisi veya yetkisi değildir.

GitHub'a tek genel yorum yazmak istersen:

> Hesabım, takvimde tarih seçimi ve oda kapatma onayı güzel ilerlemiş. Hesap testlerinin CI'a eklenmesi de iyi. Onaydan önce birkaç noktayı kapatalım: mevcut süper kullanıcının parola ekranını normal yöneticiden koruyalım, akademisyen düzenlerken fakültenin boşaltılmasını engelleyelim ve e-posta akışında giriş kilidini koruyalım. CI'da kapsam raporuna ek olarak eşik kontrolünü de netleştirelim. Benim dalımda bu değişikliklerin bir kısmı zaten uyarlanmış durumda; eski dosyaları doğrudan taşımadan ortak sürümü karşılaştıralım.

Bu çalışma yalnız rapor üretmiştir. Kaynak kod düzeltilmedi, Zeynep'in dalı değiştirilmedi, commit/push/merge veya GitHub review gönderimi yapılmadı.
