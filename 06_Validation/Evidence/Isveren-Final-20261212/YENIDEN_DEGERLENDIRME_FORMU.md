# Koşullu kabul yeniden değerlendirme formu

Kaynak: PR #22 / ecf80368b891c4a20b9d9653d8a23f3d9de9c69f. Önceki Koşullu Kabul iki işverence teyit edildi. Güncel nihai karar KABUL. Her maddenin geliştirici kanıtı ve bağımsız işveren yürütmesi ayrı kayıtlıdır.

## KK-01 NFR-04/BG-02

- Test tarihi / sürüm: 13e8b08acc68b338844c3136bf0f49c9c3582cd0 · 12.12.2026
- Kanıt: [NFR04_Kullanilabilirlik_Raporu.md](../../NFR04_Kullanilabilirlik_Raporu.md)
- Geliştirici açıklaması: Güncel beş anonim ilk kullanıcı, görev başına 5/5. Hata sayıları ve ayrı saatler yok; bağımsız ilk kullanımın yeterliliği işveren kararına bağlı.
- Doğrulanan kanıt özeti: Geliştiricinin bildirdiği beş ilk kullanıcı, mobil cihazlar ve sentetik hesaplar. Her görev 5/5 yardımsız ve 180 saniyenin altında; ortalamalar 17,2 / 8,6 / 28,4 sn. İlk seriden ayrı.
- Sınırlılık: Hata sayısı, katılımcı bazında saat ve cihaz modeli yok. Bağımsız işveren ölçümü yok; güncel aday farklı.
- Önerilen kapanış: Açık: ölçütler bildirilen sürümde karşılanıyor. İki işveren kanıtı yeterli bulursa koşulu ekip ölçümü olarak kapatabilir; bağımsız ölçüm şartı korunursa ek oturum gerekir.
- İşveren yeniden değerlendirmesi / gözlem: 12.12.2026 tarihli ortak işveren beyanıyla onaylandı.
- Mevcut kanıt yeterli mi? Ortak KABUL değerlendirmesinde dikkate alındı. Teknik sınırlar ve takip aşağıda.
- Ek test sonucu ve kanıtı: Bu yeniden değerlendirmede yeni test yürütülmedi.
- Madde kararı: Açık takip — geliştirici ölçümü kabul kararında değerlendirildi; bağımsız oturum ve hata adetleri teyit edilmedi.
- Eray onayı ve gerçek tarih: 12.12.2026, ortak beyan.
- Tunahan onayı ve gerçek tarih: 12.12.2026, ortak beyan.

## KK-02 Firefox

- Test tarihi / sürüm: c326d68 / 00549448… tarihsel geliştirici koşusu; güncel 48d6b70… için CI beyanı
- Kanıt: [firefox.txt](../../../05_Dynamic_Testing/Evidence/Final/firefox.txt)
- Geliştirici açıklaması: Geliştirici 20/20 geçmiş koşu ve güncel CI bağlantısı vardır. Ekli ekranlar eski UI33 görsel kaydıdır, güncel aday ekranı olarak sunulmaz.
- Doğrulanan kanıt özeti: firefox.txt: Firefox 159.0, 20 Pass, 107,085 sn. UI33 görselleri ayrı tarihsel kayıt.
- Sınırlılık: Güncel CI 48982269583 ve 48977094492 dışarıdan erişilemedi; head SHA ve iş sonuçları teyit edilemedi.
- Önerilen kapanış: Açık: güncel CI artefaktı veya açık tarihsel kanıt kabulü; bağımsız Firefox koşusu yok.
- İşveren yeniden değerlendirmesi / gözlem: 12.12.2026 tarihli ortak işveren beyanıyla onaylandı.
- Mevcut kanıt yeterli mi? Ortak KABUL değerlendirmesinde dikkate alındı. Teknik sınırlar ve takip aşağıda.
- Ek test sonucu ve kanıtı: Bu yeniden değerlendirmede yeni test yürütülmedi.
- Madde kararı: Açık takip — tarihsel Firefox kanıtı mevcut; güncel CI doğrulanmadı.
- Eray onayı ve gerçek tarih: 12.12.2026, ortak beyan.
- Tunahan onayı ve gerçek tarih: 12.12.2026, ortak beyan.

## KK-03 PostgreSQL/eşzamanlılık

- Test tarihi / sürüm: c326d68 / 00549448… tarihsel; smtp-postgres.txt ayrı yerel geliştirici koşusu; güncel 48d6b70… için CI beyanı
- Kanıt: [smtp-postgres.txt](../../../05_Dynamic_Testing/Evidence/Final/smtp-postgres.txt)
- Geliştirici açıklaması: 197 Pass/3 Skip. Tam log eşzamanlı transaction test adlarını içerir. Bağımsız ekip koşusu değildir.
- Doğrulanan kanıt özeti: postgres.txt: 197 keşif, 194 Pass/3 Skip. smtp-postgres.txt: 200 keşif, 197 Pass/3 Skip. Eşzamanlılık ve üç SMTP yapılandırma testi görülüyor.
- Sınırlılık: İkinci ham log tek başına SHA içermiyor. SMTP taşıma regresyonu mock; gerçek Gmail ayrı. Güncel CI teyit edilemedi.
- Önerilen kapanış: Açık: iki log ayrı destekleyici kanıt. Güncel aday bağlantısı teyit edilmeli veya işveren tarihli geliştirici kanıtını açıkça kabul etmeli.
- İşveren yeniden değerlendirmesi / gözlem: 12.12.2026 tarihli ortak işveren beyanıyla onaylandı.
- Mevcut kanıt yeterli mi? Ortak KABUL değerlendirmesinde dikkate alındı. Teknik sınırlar ve takip aşağıda.
- Ek test sonucu ve kanıtı: Bu yeniden değerlendirmede yeni test yürütülmedi.
- Madde kararı: Açık takip — iki tarihli PostgreSQL logu değerlendirildi; güncel CI ve ikinci logun tekil SHA bağı açık.
- Eray onayı ve gerçek tarih: 12.12.2026, ortak beyan.
- Tunahan onayı ve gerçek tarih: 12.12.2026, ortak beyan.

## KK-04 Performans

- Test tarihi / sürüm: c326d68 · 12.12.2026
- Kanıt: [summary.json](../../../05_Dynamic_Testing/Evidence/Final/Performance/summary.json)
- Geliştirici açıklaması: 20 kullanıcı, 30 oda, 1000 kayıt, 309,6 sn; 10711 istek/0 hata; p95 200 ms. Güncel adayda yeniden yük ölçüldü denmez.
- Doğrulanan kanıt özeti: 30 oda, 1.000 başlangıç rezervasyonu, 20 kullanıcı, 309,6 sn, 10.711 istek, sıfır hata, toplam p95 200 ms; takvim 91 ms, rezervasyon 240 ms.
- Sınırlılık: Ölçüm tarihsel geliştirici yükü. Güncel adayda veya bağımsız ekipçe yük koşulmadı.
- Önerilen kapanış: Tarihsel ölçüt sağlandı; işveren tarihli ölçümü yeterli görürse kapanış önerilir. Güncel tekrar istenirse açık.
- İşveren yeniden değerlendirmesi / gözlem: 12.12.2026 tarihli ortak işveren beyanıyla onaylandı.
- Mevcut kanıt yeterli mi? Ortak KABUL değerlendirmesinde dikkate alındı. Teknik sınırlar ve takip aşağıda.
- Ek test sonucu ve kanıtı: Bu yeniden değerlendirmede yeni test yürütülmedi.
- Madde kararı: Tarihsel ölçüt için Koşul kapandı — geliştirici ölçümü mevcut kabul için değerlendirildi; bağımsız ve güncel yük koşusu yok.
- Eray onayı ve gerçek tarih: 12.12.2026, ortak beyan.
- Tunahan onayı ve gerçek tarih: 12.12.2026, ortak beyan.

## KK-05 Kalıcılık

- Test tarihi / sürüm: Final geliştirici süreç kaydı; JSON’da ayrı SHA/tarih yok
- Kanıt: [persistence.json](../../../05_Dynamic_Testing/Evidence/Final/persistence.json)
- Geliştirici açıklaması: İki ayrı süreçte kayıt okundu. Önceki Improvement/Integration kayıtları destek; bağımsız yeniden başlatma veya bu paketleme sırasında yeni test değildir.
- Doğrulanan kanıt özeti: persistence.json: iki ayrı süreç, oluşturulan ve okunan kurgusal değer aynı; passed=true. Improvement/Integration tarihsel destek.
- Sınırlılık: Tekil logda sürüm bağı yok. Güncel adayda bağımsız uygulama yeniden başlatma yok.
- Önerilen kapanış: Açık: sürüm bağı/yeniden başlatma teyidi veya işverenin mevcut kapsamı açıkça kabulü.
- İşveren yeniden değerlendirmesi / gözlem: 12.12.2026 tarihli ortak işveren beyanıyla onaylandı.
- Mevcut kanıt yeterli mi? Ortak KABUL değerlendirmesinde dikkate alındı. Teknik sınırlar ve takip aşağıda.
- Ek test sonucu ve kanıtı: Bu yeniden değerlendirmede yeni test yürütülmedi.
- Madde kararı: Açık takip — iki süreç kanıtı değerlendirildi; ayrı SHA ve güncel bağımsız yeniden başlatma yok.
- Eray onayı ve gerçek tarih: 12.12.2026, ortak beyan.
- Tunahan onayı ve gerçek tarih: 12.12.2026, ortak beyan.

## KK-06 Gerçek SMTP

- Test tarihi / sürüm: 5e9286e9fbd47ab622e3a7da03c30bb25f4b042e · 12.12.2026, gönderim 11:18:47 UTC
- Kanıt: [gmail-real-confirmed.json](../../../05_Dynamic_Testing/Evidence/Final/gmail-real-confirmed.json)
- Geliştirici açıklaması: Gerçek kutu, link ve öğrenci girişi kullanıcı teyidiyle Pass. Güncel ağaçta mock/Edge regresyonu ayrı. Bağımsız SMTP/HTTPS kontrolünün yerine otomatik olarak geçmez.
- Doğrulanan kanıt özeti: Gmail 587 STARTTLS, kullanıcı teslimi, bağlantıdan doğrulamayı ve girişini teyit etti. Güncel mock taşıma ve Edge/Chromium regresyonu ayrı.
- Sınırlılık: Posta kutusu veya son giriş bağımsız otomasyonla gözlenmedi; gecikme/tam teyit saati yok; güncel adayda bağımsız SMTP/HTTPS yok.
- Önerilen kapanış: Açık: işveren kullanıcı teyidini yeterli bulursa o kapsamda kapanabilir; bağımsız gerçek SMTP iddiası korunmaz.
- İşveren yeniden değerlendirmesi / gözlem: 12.12.2026 tarihli ortak işveren beyanıyla onaylandı.
- Mevcut kanıt yeterli mi? Ortak KABUL değerlendirmesinde dikkate alındı. Teknik sınırlar ve takip aşağıda.
- Ek test sonucu ve kanıtı: Bu yeniden değerlendirmede yeni test yürütülmedi.
- Madde kararı: Açık takip — kullanıcı teyidi değerlendirildi; bağımsız gerçek SMTP/HTTPS koşusu yok.
- Eray onayı ve gerçek tarih: 12.12.2026, ortak beyan.
- Tunahan onayı ve gerçek tarih: 12.12.2026, ortak beyan.

## KK-07 UAT-02/03 sınırları

- Test tarihi / sürüm: 881e8f3 manuel · 12.12.2026; 48d6b70… geliştirici regresyonu
- Kanıt: [verified-uat.json](../UAT-20261212/verified-uat.json)
- Geliştirici açıklaması: İptal isteği ayrı zaman damgası ve talep öncesi görüntü yok. Bağımsız tamamlayıcı kanıt istenip istenmediği işverene ait.
- Doğrulanan kanıt özeti: UAT-02/03 Pass; yerel özgün UAT ZIP hash’i anonim özetle eşleşiyor. Hedefli log 60 dk ve 10 karakter/doluluk testlerini geçti.
- Sınırlılık: İptal isteğine özel zaman damgası ve talep öncesi form görseli yok. Sabit saat ve kullanıcı oturum kaydı önceki testin sınırını destekler; yeni manuel koşu yok.
- Önerilen kapanış: Fonksiyonel koşul için kapanış önerilir; eksik artefaktlar açıkça korunur. İşveren isterse bağımsız tamamlayıcı kanıt.
- İşveren yeniden değerlendirmesi / gözlem: 12.12.2026 tarihli ortak işveren beyanıyla onaylandı.
- Mevcut kanıt yeterli mi? Ortak KABUL değerlendirmesinde dikkate alındı. Teknik sınırlar ve takip aşağıda.
- Ek test sonucu ve kanıtı: Bu yeniden değerlendirmede yeni test yürütülmedi.
- Madde kararı: İşlevsel kapsamda Koşul kapandı — UAT-02/03 Pass; iki eksik manuel artefakt takipte.
- Eray onayı ve gerçek tarih: 12.12.2026, ortak beyan.
- Tunahan onayı ve gerçek tarih: 12.12.2026, ortak beyan.

## KK-08 UAT-05 keşif/önizleme/yeniden açma

- Test tarihi / sürüm: 881e8f3 manuel · 12.12.2026; 48d6b70… geliştirici regresyonu
- Kanıt: [UAT_GELISTIRICI_YANITI.md](../../UAT_GELISTIRICI_YANITI.md)
- Geliştirici açıklaması: Manuel akışta yardım alındı. Önizleme sayısı ve yeniden açma doğrulanmadı. Arayüz değişikliği uygulanmadı; bağımsız yardımsız tekrar ihtiyacını işveren belirler.
- Doğrulanan kanıt özeti: AC-09.3 manuel iki iptal Pass; hedefli regresyonda iki iptal Pass. Tarihli geliştirici loglarında sayılı onay ve yeniden açma kaydı var. UAT-UX-01 yanıtı gönderildi.
- Sınırlılık: Manuel keşifte ChatGPT desteği alındı; önizleme sayısı doğrulanmadı; yeniden açma yürütülmedi. PR’da arayüz değişikliği yok.
- Önerilen kapanış: AC-09.3 Pass korunur. Keşfedilebilirlik, manuel önizleme ve yeniden açma alt kapsamı açık; işveren önceliği ve tekrar ihtiyacı kararı gerekli.
- İşveren yeniden değerlendirmesi / gözlem: 12.12.2026 tarihli ortak işveren beyanıyla onaylandı.
- Mevcut kanıt yeterli mi? Ortak KABUL değerlendirmesinde dikkate alındı. Teknik sınırlar ve takip aşağıda.
- Ek test sonucu ve kanıtı: Bu yeniden değerlendirmede yeni test yürütülmedi.
- Madde kararı: AC-09.3 Pass; yardımcı destek, manuel önizleme/yeniden açma ve görünürlük açık takip.
- Eray onayı ve gerçek tarih: 12.12.2026, ortak beyan.
- Tunahan onayı ve gerçek tarih: 12.12.2026, ortak beyan.

## KK-09 SRS/Review/CR-03

**Tarihsel bağlam:** Aşağıdaki geliştirici açıklaması, sınırlılık ve ilk kapanış önerisi, ortak yeniden değerlendirme öncesindeki durumu kaydeder. Bu ifadeler güncel onay durumunu göstermez. Isveren A ve Isveren B, 12.12.2026 tarihli ortak beyanla SRS v1.0, RR-01–05 kararları ve CR-03 kapsam değişikliğini onayladı. Güncel nihai karar **KABUL**.

- Test tarihi / sürüm: 12.12.2026 Eray beyanı; PR #22 ecf8036; yeni SRS v1.0 onay adayı
- Kanıt: [ISVEREN_ONAY_FORMU.md](../../../01_Requirements/ISVEREN_ONAY_FORMU.md)
- Geliştirici açıklaması (tarihsel): SRS v1.0 ve Requirements Review kapanışı için mevcut alanlar doldurulmalı. Özgün UAT PDF beyanının kendisi bu arşivde yok.
- Doğrulanan kanıt özeti: CR-03 kapsamı önceki tarihli Eray beyanında onaylandı. Yeni bütünleşik aday ve geliştirme sonrası inceleme taslakları hazır.
- Sınırlılık (yeniden değerlendirme öncesi): Tunahan onayı, iki gerçek bireysel inceleme ve ortak kapanış, sürüme bağlı iki işveren SRS onayı verilmedi.
- İlk kapanış önerisi (tarihsel): Açık: CR-03 önceki beyanı korunur. SRS/Review için iki işveren karar verene kadar kapanmaz.
- İşveren yeniden değerlendirmesi / gözlem: 12.12.2026 tarihli ortak işveren beyanıyla onaylandı.
- Mevcut kanıt yeterli mi? Ortak KABUL değerlendirmesinde dikkate alındı. Teknik sınırlar ve takip aşağıda.
- Ek test sonucu ve kanıtı: Bu yeniden değerlendirmede yeni test yürütülmedi.
- Madde kararı: Ortak belge ve kapsam onayı için Koşul kapandı — SRS v1.0, RR-01–05 kararları ve CR-03 onaylandı. Geliştirici belge eşitlemeleri takipte.
- Eray onayı ve gerçek tarih: 12.12.2026, ortak beyan.
- Tunahan onayı ve gerçek tarih: 12.12.2026, ortak beyan.

## Nihai karar

Önceki karar Isveren A’nın 12.12.2026 tarihli Koşullu Kabul beyanıdır. İki işveren bu tarihsel kararı teyit etti.

Kabul / Koşullu Kabul / Ret: **KABUL**.  
Açık kalan maddeler ve gerekçe: [Nihai kabul kaydında](Nihai_Kabul_Kaydi.md) kabulü engellemeyen takipler olarak belirtilmiştir.  
Onaylanan SRS sürümü / SHA ve dosya: [SRS v1.0 PDF](SRS_v1.0.pdf), `25a5ebe6247b07fada0c8e7743eaeae6c0650b71e95cd66efb5e621ffd7ae667`.  
Requirements Review kapanış kaydı: [Ortak inceleme kaydı](Ortak_Inceleme_Kaydi.md).  
İşverenlerin gerçek onayları / tarih / kanıt bağlantısı: Isveren A ve Isveren B; 12.12.2026 ortak beyanı; [Nihai kabul kaydı](Nihai_Kabul_Kaydi.md).
