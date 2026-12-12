> Güncel teslim notu: 12.12.2026 güncel durum: işverenlerin ortak nihai kararı Kabul. SRS v1.0, RR-01–RR-05 ve CR-03 onaylıdır. Bağımsız UAT 5 Pass / 0 Fail / 0 Blocked / 0 Not Run; yeniden değerlendirmede yeni bağımsız test yapılmadı. Gerçek Gmail teslimi, doğrulama ve öğrenci girişi teyit edildi; tekrar gönderim yapılmadı. PR #22 ve #23 main dalına birleştirildi. Main referansı cac06977943f95adf7e92ff0e5ab1191b9459ebc. Merge sonrası CI #54 başarılı (test, Chromium, Firefox). v1.1-teslim.2 bu main commit’ini gösterir. Bu belge düzeltmeleri ayrı PR ile sunulur; mevcut etiketler değişmez. Yeni nihai etiket ancak düzeltme PR’sinin merge işleminden sonra oluşturulabilir.
> Aşağıdaki önceki aşama ve inceleme kayıtları tarihseldir; eski bekleyen işlemler güncel yapılacaklar listesi değildir.

# Güncel CR-03 onayı

SRS v1.0 ve CR-03 kapsamı 12.12.2026 iki işveren ortak beyanıyla onaylı; imzalı belge değil. İşlev/token/kilit kuralları değiştirilmedi. Nihai karar Kabul. RR-02/05 yeni parola/önceki parola reddi belgelerde ve RTM’de eşlendi.

## Tarihsel kayıt

# CR-03 — Öğrenci e-posta sahipliği doğrulaması

10 Aralık 2026. Önceki CR-01 ve CR-02 kayıtları incelendi; bu kimlik benzersizdir. Değişiklik gerekçesi: adres uzantısı, adres sahipliğini kanıtlamaz. Öğrenci bu talepte işveren görüşmesinde e-posta doğrulamasına onay verildiğini bildirdi. Mevcut olmayan imza/mesaj üretilmedi. Gerçek kanıt bağlantısı: **bekleniyor**. İşveren kişi/tarih/imza veya mesaj dosyası: **bekleniyor**. Bu belge imzalı SRS v1.0 değildir.

Onay yalnızca öğrenci e-posta doğrulamasıdır. Şifre sıfırlama, genel bildirim, SMS, üniversite bilgi sistemi, haftalık tekrar ve panelden tam yetkili yönetici oluşturma kapsam dışı kalır. Akademisyen/yönetici giriş kuralları değişmez. E-posta adresini kullanıcı tarafından değiştirme eklenmez.

Etkilenenler: FR-01/02 kayıt-giriş, FR-04/11 öğrenci işlemleri, NFR-02/03 güvenlik, hesap modeli/migration, middleware, servis rol kilidi, posta altyapısı, yeni E-08 ekranları, test/RTM/risk/README. Yeni kimlikler SRS_CR03_Revision.pdf ve Stage3_Traceability.json içindedir. v0.1 ve eski v1.0/v1.1 Git etiketleri değiştirilmez.

Teknik kararlar: 24 saat geçerlilik, 60 saniye bekleme, hesap başına saatte 5 ve IP başına saatte 10 girişim; hepsi sunucu ayarıdır. Başarısız/uygunsuz girişimler IP sayacına girer. Hesap kilidi ve transaction ile sınırlar eş zamanlılıkta korunur. Kullanıcı kayıtlarında yalnız nonce SHA-256 özeti saklanır; imzalı token hesap/e-posta/nonce içerir. E-posta adresi değişirse token iptal olur. Tüketim tekrar kullanılamaz, rol veya aktiflik/kilit durumu değişmez. Bağlantı güvenilir PUBLIC_APP_URL üzerinden üretilir, Host başlığı kullanılmaz.

Eski inert email_verified=True bayrağı sahiplik kanıtı değildir. 0007 yalnız öğrencileri doğrulanmamış yapar; kullanıcı/şifre/kilit/aktiflik ve rezervasyon/randevu ilişkileri korunur. Gerçek mevcut veritabanına bu çalışmada geçiş uygulanmadı. Veri yedeği, migrate --plan ve staging geçişi gerekir. Temiz/ortak/Dilara/Zeynep şemaları izole testlerde doğrulandı. Her geçmiş şemayı koruyan önceki migration dosyaları değişmedi.

Riskler: e-posta bombardımanı (IP/hesap limiti), token ifşası (URL fragmenti, aynı origin referrer, uygulama loglarında token yok), replay (kilit/tek kullanım), SMTP yokluğu (kapalı hata ve yeniden deneme), geçişte eski öğrenci erişiminin doğrulamaya yönlenmesi (iletişim ve gerçek SMTP kurulum planı). Posta sahipliği aktif üniversite öğrenciliğinin kesin kanıtı değildir.

Doğrulama: EP, 24 saat ve 60 saniye BVA, karar tablosu ve durum geçişi; token bozulması/replay/adres değişimi/teslim hatası/rol ve CSRF/PG yarışları. Ham sonuçlar Evidence/Stage3 altında; bağımsız insan kabulü beklenir.

Doğrulama durumu öğrenci oturum hash’ine bağlanır. False/True değişimi eski oturumları geçersizleştirir; doğrulama öncesi oturum sahiplik onayıyla doğrudan yetki kazanmaz. Kullanıcı yeniden giriş yapar; mevcut kilit kontrolü çalışır. Akademisyen/yönetici oturum hash kuralı değişmez.

## Son SMTP hazırlığı - 12.12.2026

Django SMTP backend korunur. 587 STARTTLS/465 SSL ayarları ayrıldı; üretimde ikisinin kapalı/açık olması reddedilir. Doğrulama maili yeni parola adımını açıklar. Token/kilit/limit kuralları değişmez. SMTP transport ve doğrulama testleri 21 Pass; bunlar gerçek teslim değildir. Harici hesap/gönderen ve alıcı kutusu erişimi sağlanmadığı için inbox teslimi Not Run. Şifre sıfırlama/bildirim eklenmedi. README kurulum ve gerçek teslim kayıt adımlarını içerir.

UAT paketinin gönderildiği kullanıcı tarafından bildirildi. Gönderilen ZIP’in SHA/manifesti ve tarih beyanı henüz iletilmedi; sürüm tahmin edilmez. Mevcut eski paket üzerine yeni gönderim yapılmış sayılmaz. Bu sürümde yeniden test kapsamı: yeni kayıt/doğrulama/yeniden gönderim/hatalı teslim ve TLS yapılandırması. UAT-01–05 iş kuralları değişmedi; yeni sürüme kabul aktarılırsa bu beş senaryonun kısa regresyonu ve ek CR-03 doğrulaması istenir.

## Gerçek teslim teyidi

Gerçek Gmail SMTP sonucu - 12.12.2026

CR03-SMTP-REAL-01: Pass. 5e9286e sürümünde normal öğrenci kayıt formundan Gmail SMTP (587 STARTTLS) gönderimi yapıldı; uygulama gönderim hatası göstermedi. Kullanıcı iletinin Gmail kutusuna ulaştığını, bağlantıyla adresini doğruladığını ve öğrenci hesabıyla giriş yaptığını bu görüşmede teyit etti. Posta kutusu, doğrulama ve giriş sonucunun kaynağı kullanıcı teyididir; otomasyonun posta kutusunu okuduğu iddia edilmez. Tam tamamlanma saati ve teslim gecikmesi ölçülmedi. Adres, parola, token veya SECRET_KEY raporlanmaz. Kanıt: Evidence/Final/gmail-real-confirmed.json.

Geçerli/geçersiz/süresi dolmuş/tekrar token, kilit/pasiflik ve yeniden gönderme testleri korunur. Yeni gerçek kutu denemesi yalnız geçerli kayıt-link-giriş akışıdır; diğer negatif senaryolar mevcut otomatik testlerde Pass. Yerel gizli anahtar yalnız özel .env içinde yenilendi; Git/ZIP dışında kaldı. Bu raporlama güncellemesinde üretim kodu değişmedi.

Korunan sonuçlar: PostgreSQL 197 Pass / 3 Skip / 0 Fail; SQLite 184 Pass / 16 Skip / 0 Fail (200 keşif). 21 Unit, 176 Integration ve 20 farklı System senaryosu. Dört ayrı yerel ayar testi Pass. PR #7 CI #38/#39 bütün işleriyle success. Satır %95,21, dal %84,19; ayrı AST deyim 1060/1111 = %95,41. Yöntem ve sınırlar korunur. Gerçek SMTP senaryosu 200 otomatik testin içine tekrar eklenmez; bir ayrı gerçek teslim doğrulamasıdır.

Bağımsız UAT hâlâ 5 Not Run. Eray/Tuna sonuçları ve işveren SRS/Review/CR-03 onayları gelmedi. SMTP kullanıcı teyidi işveren kapsam onayı veya bağımsız UAT değildir. NFR-04 süreleri korunur; ilk kullanım, yardımsızlık, tarih/sürüm ve geri bildirim teyitleri eksiktir. Hoca erişimi kimliği ve bireysel sunum teyitleri açık kalır.

Tahmini değerlendirme 81/100: System ve fonksiyonel olmayan testler 5/7 yerine 6/7. Yalnız gerçek SMTP teslimi/doğrulama kanıtı için +1; NFR-04 eksikliği nedeniyle tam puan verilmez. Diğer 14 kriter değişmedi, aynı kanıt tekrar puanlanmadı. Nihai not öğretim üyesine aittir.
