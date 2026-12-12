# Final teslim takibi — 12.12.2026

## Güncel kullanılabilirlik ve teslim durumu

- Beş ilk kullanıcı, üç görevin her birini yardımsız ve 180 saniye içinde tamamladı. NFR-04 ve BG-02 süre ve tamamlama eşikleri karşılandı. Hata adetleri ayrıca ölçülmedi. [Katılımcı kaydı](06_Validation/DEGERLENDIRME_KAYDI.md#nfr-04-kullanılabilirlik-ölçümü).
- Bağımsız UAT sonuçları ve kabul kararı ile Eray ve Tuna'nın SRS v1.0, gereksinim incelemesi ve CR-03 onayları bekleniyor.
- Güncel teslim commit'i ve CI bilgisi ZIP manifestinde belirtilir. `v1.1` tarihsel sürüm etiketi olarak saklanır.

Önceki bölümler önceki denetim anlarının kaydıdır. Güncel NFR-04 sonuçları bu ilk bölümde ve final PDF eklerindedir.

### 17 Aralık canlı sunumu

1. Ayrı demo veritabanını [demo kurulumuyla](DEMO_DATA.md) hazırlayın. Öğrenci, akademisyen ve yönetici girişini önceden deneyin.
2. Öğrenci hesabıyla oda rezervasyonu ve akademisyen randevusu talebi oluşturun. Akademisyen hesabıyla talebi onaylayın.
3. Bir rezervasyon veya randevu testini canlı çalıştırın ve teslim SHA’sının CI sonucunu açın.
4. BUG-01 için başarısız CI kaydını ve düzeltme sonrası sonucu karşılaştırın. Kalite metriklerinden kapsam, performans ve kullanılabilirlik sonuçlarını gösterin.
5. Zeynep ve Dilara kendi katkılarını ve testlerini [bireysel katkı raporu](08_Final_Assessment/Individual_Contributions.pdf) üzerinden ayrı ayrı teyit etsin ve anlatsın.

## Güncel gerçek SMTP teyidi

Gerçek Gmail SMTP sonucu - 12.12.2026

CR03-SMTP-REAL-01: Pass. 5e9286e sürümünde normal öğrenci kayıt formundan Gmail SMTP (587 STARTTLS) gönderimi yapıldı; uygulama gönderim hatası göstermedi. Kullanıcı iletinin Gmail kutusuna ulaştığını, bağlantıyla adresini doğruladığını ve öğrenci hesabıyla giriş yaptığını bu görüşmede teyit etti. Posta kutusu, doğrulama ve giriş sonucunun kaynağı kullanıcı teyididir; otomasyonun posta kutusunu okuduğu iddia edilmez. Tam tamamlanma saati ve teslim gecikmesi ölçülmedi. Adres, parola, token veya SECRET_KEY raporlanmaz. Kanıt: Evidence/Final/gmail-real-confirmed.json.

Geçerli/geçersiz/süresi dolmuş/tekrar token, kilit/pasiflik ve yeniden gönderme testleri korunur. Yeni gerçek kutu denemesi yalnız geçerli kayıt-link-giriş akışıdır; diğer negatif senaryolar mevcut otomatik testlerde Pass. Yerel gizli anahtar yalnız özel .env içinde yenilendi; Git/ZIP dışında kaldı. Bu raporlama güncellemesinde üretim kodu değişmedi.

Korunan sonuçlar: PostgreSQL 197 Pass / 3 Skip / 0 Fail; SQLite 184 Pass / 16 Skip / 0 Fail (200 keşif). 21 Unit, 176 Integration ve 20 farklı System senaryosu. Dört ayrı yerel ayar testi Pass. PR #7 CI #38/#39 bütün işleriyle success. Satır %95,21, dal %84,19; ayrı AST deyim 1060/1111 = %95,41. Yöntem ve sınırlar korunur. Gerçek SMTP senaryosu 200 otomatik testin içine tekrar eklenmez; bir ayrı gerçek teslim doğrulamasıdır.

Bağımsız UAT hâlâ 5 Not Run. Eray/Tuna sonuçları ve işveren SRS/Review/CR-03 onayları gelmedi. SMTP kullanıcı teyidi işveren kapsam onayı veya bağımsız UAT değildir. NFR-04 süreleri korunur; ilk kullanım, yardımsızlık, tarih/sürüm ve geri bildirim teyitleri eksiktir. Hoca erişimi kimliği ve bireysel sunum teyitleri açık kalır.

Tahmini değerlendirme 81/100: System ve fonksiyonel olmayan testler 5/7 yerine 6/7. Yalnız gerçek SMTP teslimi/doğrulama kanıtı için +1; NFR-04 eksikliği nedeniyle tam puan verilmez. Diğer 14 kriter değişmedi, aynı kanıt tekrar puanlanmadı. Nihai not öğretim üyesine aittir.

Aşağıdaki SMTP Not Run/teyit bekleniyor ifadeleri önceki tarihli durumdur.

## Son teknik ve akademik kapanış - 12.12.2026

Güncel main `8f745a4`: PR #6 birleştirilmiş, önceki PR #2/#4 kapanışları ve karşılıklı incelemeler tamam. Mevcut v1.0/v1.1 etiketleri korunur. Bu güncelleme yalnız mevcut e-posta doğrulamasının SMTP ayarlarını ve ölçüm/teslim belgelerini tamamlar; şifre sıfırlama/bildirim veya yeni UI yoktur.

PostgreSQL: **200 keşif / 197 Pass / 3 Skip / 0 Fail**. SQLite: **200 / 184 Pass / 16 Skip / 0 Fail**. Seviye: **21 Unit, 176 Integration** (PostgreSQL Pass), mevcut **20 farklı System** senaryosu. Yeni hedefli SMTP/doğrulama paketi 21 Pass. Geçerli/geçersiz/süresi dolmuş/tekrar token ve kilit/pasiflik testleri geçti. Ruff temiz; migration farkı yok. Retest: düz metin veya çakışan TLS üretimde reddedilir; SSL/STARTTLS transport mock testleri Pass. Tam koşu en az beş eski rol/profil/rezervasyon regresyonunu tekrar içerir. Eski testler ve kanıtlar silinmedi.

Kapsam: yürütülebilir satır **1133/1190 = %95,21**, dal **229/272 = %84,19**; satır oranı statement olarak yeniden adlandırılmadı. Ayrı AST deyim ölçümü **1060/1111 = %95,41** (SQLite). Python 3.14 üzerinde test sürecinde AST statement girişlerine bellek içi prob yerleştirildi; dosya kaynakları değiştirilmedi. Aynı satırdaki deyimler ayrı sayılır, docstringler korunur, çalışmayan deyimler kapsanmış görünmez. Yöntem bir proje ölçümüdür; ifade/bytecode dal kapsamı veya harici sertifikasyon değildir. Compound başlıklar ve deklarasyonlar dahildir; işaretlenemeyen derleyici düğümleri paydada korunur. İlk opcode tanısı nihai ölçüm değildir. Öztest ve ham çıktı Evidence/Final altında. CI'a ayrı %80 AST deyim kontrolü eklendi; mevcut satır/dal kapıları gevşetilmedi.

SMTP: mevcut Django backend’i, 587 STARTTLS veya 465 SSL. Üretimde tam bir şifreleme yöntemi zorunlu; her ikisi kapalı/açık reddedilir. Gerçek hesap/anahtar ve alıcı kutusu erişimi verilmedi. **Gerçek SMTP teslimi Not Run**, mock transport başarısı inbox teslimi değildir. Yeni mail metni farklı yeni parola adımını açıklar. Ortam değişkenleri ve sağlayıcı seçenekleri README’dedir. Testler locmem/mock kullanır, gerçek kişilere mail gitmez. Yeni hesap veya ücretli hizmet alınmadı.

NFR-04: K01–K05 bildirimlerinde rezervasyon 42/35/58/47/81, iptal 18/14/23/19/32, randevu 56/48/72/63/95 sn. Ortalamalar 52,6 / 21,2 / 66,8 sn; her görevde süre uygunluğu 5/5 (%100), eşik 4/5 ve <=180 sn. Eksikler: test tarihi, uygulama SHA, ilk kullanım, yardımsız başarılı tamamlama teyidi ve gerçek geri bildirimler. Kişisel isimler yok; kesin kabul henüz verilmez.

UAT paketi Eray/Tuna’ya gönderildi (kullanıcı beyanı); bağımsız sonuçlar henüz yok: **5 Not Run**. Gönderilen dosyanın tarih/manifest SHA’sı bildirilmedi; sürüm uydurulmadı. Yeni ZIP eski gönderilen paket yerine geçmişe dönük kullanılamaz. Bu sürümde CR-03 kayıt/doğrulama/yeniden gönderim/teslim hatası ve TLS senaryoları etkilenir. UAT-01–05 iş kuralları değişmedi; yeni sürüme kabul aktarımında bu beş akışın regresyonu ve CR-03 eki yeniden kontrol edilmelidir.

Önceki 15 kriter korunur. Yeni statement ölçümü teknik kapsam boşluğunu kapattı; aynı kod review/idari merge için puan eklenmedi. Tahmini **80/100**: kalite metrikleri kriteri 4’ten 5/5’e; diğerleri 8,7,2,6,8,4,5,10,8,5,0,4,5,3 olarak değişmedi. İşveren onayı, insan UAT ve sunum gerçekleşmiş gibi değerlendirilmedi. Gerçek SMTP/NFR-04 koşul teyidi eksikleri System puanında açık kalır. Nihai not öğretim üyesine aittir.

Aşağıdaki eski test sayıları, eksik statement ölçümü ve açık PR ifadeleri tarihsel kayıtlarıdır; güncel durum yukarıdadır.

## Güncel main ve kapanış kaydı - 12.12.2026

PR #5 kullanıcı tarafından `bf341864bf59a4876f5541cb4c8f90cf5f0cffa9` ile main’e birleştirildi (12.12.2026 01:51:25 Türkiye). Main [CI #32](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/actions/runs/48892799308) **success**. PR #2 ve #4 açıklama yorumlarıyla birleştirilmeden kapalı; PR #3 zaten birleştirilmişti. Karşılıklı review, kabul yorumları ve kaynak dallar korundu. Yeni merge veya yeniden inceleme gerekmiyor.

`03_Application` ağacı `00549448bb0f72c89696b6ca0f052e50084b43ed`; PR #5 ile main arasında uygulama ve CI farkı yok. R1/R2 korumaları, R3 kilit/pasiflik davranışı, R4 kapsam kapısı, Hesabım/profil/parola ve uygun arayüz geliştirmeleri main’de korunur. PR #4’ten alınan beş tarihli kanıtın SHA256 değerleri kaynakla eşleşir. Yeni özellik/test kodu eklenmedi; son başarılı CI yeniden doğrulandı, tamamlanan yerel tam koşu gereksiz yere tekrarlanmadı.

Bağımsız UAT **5 Not Run**; sonuç gelmedi. NFR-04 ilk kullanım/yardımsızlık/tarih/sürüm/geri bildirim teyidi, gerçek işveren onayları, gerçek SMTP teslimi ve hoca erişimi eksikleri değişmedi. Tahmini puan **79/100** olarak korunur; idari PR kapanışı için ikinci kez puan eklenmez. Mevcut v1.0/v1.1 etiketleri değiştirilmedi. Güncel GitHub kanıtı `05_Dynamic_Testing/Evidence/Final/main-merge-bf34186.json` içinde. Aşağıdaki önceki açık PR/merge bekleniyor ifadeleri bu kapanıştan önceki tarihli kayıttır.


Güncel karar: teknik aday hazır; insan kabulü eksik. Ayrıntılı kanıt ve 79/100 tahmin FINAL_AUDIT_REPORT.md içindedir.

- [x] Mevcut değişiklikler ve geçmiş korundu; GitHub dallar/PR2/3/4/Issue/CI okundu.
- [x] Son kod: PostgreSQL 194 Pass/3 Skip, SQLite 181 Pass/16 Skip; Chrome ve Firefox 20'şer Pass.
- [x] Ruff/migration/kapsam kapıları geçti; satır %95,20, dal %84,07. Deyim ölçümü ayrıca yok.
- [x] NFR-01 izole 20 kullanıcı/309,6 sn/10.711 istek/p95 200 ms/0 hata.
- [x] Katılımcı süreleri K01–K05, üç görevde süre uygunluğu 5/5; XLSX/PDF/rapor güncellendi.
- [ ] Dilara: ilk kullanım, yardımsız başarı, test tarihi/sürümü ve gerçek geri bildirimleri doğrulayıp anonim ekleyin.
- [x] Bağımsız 5 UAT senaryosu, boş gerçek sonuç/onay formu ve kurulum paketi hazır.
- [ ] Eşleştirilmiş grup: beş UAT'yi çalıştırıp sonuç/kanıt/karar/onayı doldurun. Otomatik Pass bunun yerine geçmez.
- [x] İşveren v0.1, CR-03 ve onay eksikleri tutarlı belgelendi; SRS.pdf hazır.
- [ ] Eray/Tuna: ISVEREN_ONAY_FORMU.md ile SRS v1.0, Review ve CR-03 gerçek onayını sağlayın.
- [ ] Ekip: gerçek SMTP/HTTPS posta teslimini mevcut yetkili hizmetle doğrulayın; token/parola paylaşmayın.
- [x] Gerçek review ve CI başarısızlık/başarı kanıtları, R1/R2 retest ve ≥5 regresyon korundu.
- [x] Karşılıklı code review: PR #3 Zeynep onayı; PR #4 Dilara onayı; PR #2 güncel kabul yorumu doğrulandı. Tamamlanan incelemeler tekrarlanmaz.
- [x] PR #5 main’e bf34186 ile alındı; PR #2/#4 açıklamalarla kapatıldı. İşlemleri kullanıcı yaptı; yeniden merge/inceleme gerekmiyor.
- [x] 23 PDF ve 4 XLSX güncellendi; eski sürümler korundu, render/formül kontrolleri yapıldı.
- [ ] Her öğrenci: bireysel katkı/beyan ve 17.12.2026 sunum hazırlığı.
- [ ] Zeynep: özel repoya Serap hocanın erişimini doğrulayın; mevcut oturum admin değil.
- [x] v1.0/v1.1 tarihsel etiketleri kontrol edildi ve değiştirilmedi; güncel aday ayrıca tanımlandı.

Son kayıt: `5444942` push edildi; PR #5 açık. Push #26 ve PR #27 bütün işleriyle success. ZIP temiz geçici dizinde migrate/seed iki kez/check ve üç rol UI girişi Pass; CRC/SHA256 manifest kontrolü Pass. Ham kanıtlar Evidence/Final içinde. Son teslim kaydı commiti ve aynı kod ağacının son CI durumu paket manifestinden okunur. Final ZIP ve UAT ZIP proje klasörü dışında, Masaüstü'ndedir. İçlerindeki TESLIM_MANIFEST.json gerçek SHA'yı belirtir. İnsan kabulü olmadan yeni nihai etiket veya merge uygulanmaz.

## Gmail devam kaydı

- [x] Orijinal UAT ZIP manifesti okundu: source_commit `99fcd35135fca4b2cf7d5556f227618b34bd02b9`; orijinal SHA256 5207eb4d92c16ad5240653d1966ad525c40056865a735735bc1d6cd2ee862e02, dosya değiştirilmedi.
- [x] PR #7 #36/#37 CI success; önceki test/kapsam kanıtları korundu.
- [x] 0600 özel `.env`, Gmail 587 STARTTLS ve izole yerel başlatıcı hazır; dört yapılandırma testi Pass.
- [ ] Kullanıcı `.env` içindeki dört özel alanı doldurup hazır olduğunu bildirecek.
- [ ] Gerçek öğrenci kayıt formundan gönderim; alıcı posta kutusunda kullanıcı teyidi; linkle doğrulama/yeni parola ve tekrar kullanım kontrolü. Henüz yapılmadı.
- [ ] Eray/Tuna UAT sonuçları ve işveren onayları bekleniyor; insan koşulları eksik olduğu için puan 80/100 tahmini korunur.
