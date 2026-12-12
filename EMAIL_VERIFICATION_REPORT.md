> Güncel teslim notu: 12.12.2026 güncel durum: işverenlerin ortak nihai kararı Kabul. SRS v1.0, RR-01–RR-05 ve CR-03 onaylıdır. Bağımsız UAT 5 Pass / 0 Fail / 0 Blocked / 0 Not Run; yeniden değerlendirmede yeni bağımsız test yapılmadı. Gerçek Gmail teslimi, doğrulama ve öğrenci girişi teyit edildi; tekrar gönderim yapılmadı. PR #22 ve #23 main dalına birleştirildi. Main referansı cac06977943f95adf7e92ff0e5ab1191b9459ebc. Merge sonrası CI #54 başarılı (test, Chromium, Firefox). v1.1-teslim.2 bu main commit’ini gösterir. Bu belge düzeltmeleri ayrı PR ile sunulur; mevcut etiketler değişmez. Yeni nihai etiket ancak düzeltme PR’sinin merge işleminden sonra oluşturulabilir.
> Aşağıdaki önceki aşama ve inceleme kayıtları tarihseldir; eski bekleyen işlemler güncel yapılacaklar listesi değildir.

# Aşama 3 — E-posta doğrulama

10 Aralık 2026; başlangıç 7744b76. CR-01/CR-02 incelendi; yeni değişiklik CR-03'tür. İşveren onayını öğrenci bu talepte bildirmiştir; gerçek imza/mesaj kanıtı henüz sunulmamıştır. Özgün v0.1, eski migration'lar ve v1.0/v1.1 etiketleri korunur. Teknik revizyon onaylı SRS v1.0 olarak sunulmaz.

## Mimari ve durum modeli

Yeni kayıt → doğrulama bekliyor → imzalı bağlantı + CSRF korumalı onay → doğrulandı. Geçersiz/sona ermiş/yenilenmiş bağlantı doğrulama sağlamaz. Kullanılmış bağlantı tekrar tüketilemez. Yeniden gönderim eski nonce'u iptal eder. Aktif/pasif ve beş deneme/15 dakika kilidi bu durumdan bağımsızdır. Doğrulama pasifliği/kilidi kaldırmaz; rol yükseltmez. Adres sahipliği aktif üniversite öğrenciliğinin kesin kanıtı değildir.

Zeynep'in kodundaki öğrenci giriş kapısı yaklaşımı incelendi. Yeni gereksinimler nonce rotasyonu, süre, yarış, gönderim sınırı ve mevcut hesapların geçişini gerektirdiğinden kapsamlı güvenlik katmanı eklendi. Şifre sıfırlama kodu alınmadı.

Token: 32 bayt kriptografik nonce, Django zaman damgalı imza; hesap ID/e-posta/nonce'a bağlı. Veritabanında yalnız SHA-256 nonce özeti bulunur. Varsayılan 24 saat; hesap başına 60 saniye bekleme, 5/saat ve IP başına 10/saat limitleri yapılandırılabilir. DB satır kilidi eş zamanlı doğrulama/yeniden gönderimi serileştirir. Başarısız gönderimde doğrulama bayrağı değişmez. IP anahtarları gizli anahtarla HMAC'lenir; Forwarded başlıklarına güvenilmez. Ters proxy kurulumu gerçek istemci IP politikasını ayrıca güvenli biçimde yapılandırmalıdır.

Yeniden gönderim yalnız mevcut kayıt oturumuna veya giriş yapan kullanıcının kendi adresine yöneliktir. Başka e-postayı POST ederek gönderim yaptırılamaz. Anonim yeni cihazda önce giriş gerekir. Genel mesajlar hesap varlığını ifşa etmez. HTTP yöntemleri/CSRF korunur. PUBLIC_APP_URL güvenilir köktür; Host başlığından link türetilmez. Token URL fragmentinde taşınır, sunucu erişim loguna gitmez; JS bunu formdaki gizli alana aktarır ve adres çubuğundan kaldırır. GET hesap durumunu değiştirmez. Referrer politikası same-origin'dir. İlk no-referrer denemesi yerel tarayıcıda Origin:null üretip CSRF engeline takıldı; koruma gevşetilmeden düzeltildi. İlk başarısız çıktılar korunur.

## Ortam ve posta

Gerçek SMTP bilgileri verilmedi; dış posta gönderimi doğrulanmadı. Yerel backend `apps.accounts.mailbox.EmailBackend` özel, yalnız DEBUG ortamında açılan dosya tabanlı posta kutusudur. Dizin 0700, mesaj dosyaları 0600'dır; uygulama loguna mesaj/token basmaz. Testler locmem kullanır. Üretimde HTTPS, açıkça yapılandırılmış uygulama kökü, SMTP host ve SMTP backend gereklidir; yerel backend üretimde reddedilir. Ücretli hizmet veya üniversite bilgi sistemi kullanılmadı.

Yerel demo: `/private/tmp/faculty-stage3-mail/` içindeki son `.log` mesajını yerel editörde açın. Bu, e-posta istemcisine gerçekten teslim edilmiş mesaj değildir. Tokenleri Git'e, rapora, ekran görüntüsüne veya paylaşılan loga kopyalamayın. Düz metin ve HTML posta sürümleri vardır. Bağlantı tek kullanımlık, 24 saat geçerlidir. Yerel mesaj dosyaları geçicidir; demo bitince kullanıcı silebilir.

SMTP için ortamda DJANGO_DEBUG=0, DJANGO_HTTPS=1, DJANGO_SECRET_KEY (rastgele), DJANGO_ALLOWED_HOSTS, PUBLIC_APP_URL=https://gercek-uygulama-adresi, EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend, EMAIL_HOST, EMAIL_PORT, EMAIL_HOST_USER, EMAIL_HOST_PASSWORD, EMAIL_USE_TLS ve DEFAULT_FROM_EMAIL ayarlanır. Gerçek alan adı/hesap bilgileri rapora veya örnek dosyaya yazılmaz. .env.example otomatik yüklenmez. SMTP kurulumu olmadan başarı taklidi yapılmaz; gönderim başarısızlığı Türkçe yeniden deneme açıklamasına yönelir.

## Mevcut hesapların geçişi

0007 migration'ı entegre 0006 zincirini sürdürür. Önceki inert True bayrağı kanıt olmadığı için yalnız mevcut öğrenciler False'a çevrilir; aktif/pasif, şifre hash'i, kimlik, kilit ve rezervasyon/randevu ilişkileri korunur. Akademisyen/yöneticiye doğrulama zorunluluğu eklenmez. Temiz kurulum ve ortak/Dilara/Zeynep şemalarından geçişler test edildi. Gerçek mevcut veritabanına müdahale edilmedi. Üretim geçişi öncesinde veri yedeği, migrate --plan, hazırlık ortamı denemesi ve gerçek SMTP gerekir. Geri migration doğrulanmış sayılma hakkı kazandırmaz.

Hesabım yalnız ad/soyad düzenler; e-posta değiştirme kullanıcıya açılmadı. Yönetimden öğrenci adresi değişirse model doğrulama bayrağını, tarihini ve nonce özetini sıfırlar. Yönetim ekranındaki doğrulama alanları salt okunurdur. Doğrulanmamış mevcut oturum middleware'de; doğrudan rezervasyon/randevu servisleri de kilitli güncel kullanıcı denetiminde engellenir.

## Gereksinimler ve gerçek testler

CR-03, FR-18/19, NFR-07, BR-09–12, US-11, AC-11.1–11.8, UC-06, E-08 ve BG-05 ayrı revizyondadır. [RTM](02_Test_Planning/Stage3_Traceability.json), [CR kaydı](07_Defect_Management/CR-03_EMAIL_VERIFICATION.md), [ham kanıt](05_Dynamic_Testing/Evidence/Stage3/) ve Stage3_Verification_Report.pdf sonuçları referanstır. Eski PDF/XLSX sayfaları önceki sürümlerindir.

EP: geçerli/geçersiz token, hesap/e-posta, roller. BVA: 24 saat, 60 saniye, hesap 5/saat ve IP 10/saat. Karar tablosu: doğrulama × aktiflik × kilit × rol; öğrenci işlemi yalnız doğrulanmış, aktif, uygun rolde kabul edilir. Durum geçişi: bekleyen/doğrulanmış, token süresi/yeniden gönderim/tek kullanım. PostgreSQL'de iki doğrulama yalnız bir başarılı tüketim, iki yeniden gönderim yalnız bir posta üretir. Gerçek SMTP, bağımsız UAT ve gerçek kullanılabilirlik otomasyon sonucu olarak sunulmaz.

Doğrulama durumu öğrenci oturum hash’ine bağlanır. False/True değişimi eski oturumları geçersizleştirir; doğrulama öncesi oturum sahiplik onayıyla doğrudan yetki kazanmaz. Kullanıcı yeniden giriş yapar; mevcut kilit kontrolü çalışır. Akademisyen/yönetici oturum hash kuralı değişmez.

Son sonuç: PostgreSQL 183 senaryo, 180 Pass / 3 kapsam Skip; SQLite 167 Pass / 16 Skip. Chrome ve Firefox 18’er Pass. Ek hesap etiketi kontrolü ve altı keşif regresyonu ayrı ham kayıttır; toplam benzersiz test sayısına tekrar eklenmez. Son yük 309,65 saniye, 10.268 istek/0 hata, takvim p95 120 ms, oluşturma p95 350 ms. Kapsam 1025/1081 yürütülebilir satır ve 203/244 dal; ayrı statement ölçümü değildir. Gerçek SMTP/UAT/insan ölçümü yapılmadı.
