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
