> Güncel teslim notu: 12.12.2026 güncel durum: işverenlerin ortak nihai kararı Kabul. SRS v1.0, RR-01–RR-05 ve CR-03 onaylıdır. Bağımsız UAT 5 Pass / 0 Fail / 0 Blocked / 0 Not Run; yeniden değerlendirmede yeni bağımsız test yapılmadı. Gerçek Gmail teslimi, doğrulama ve öğrenci girişi teyit edildi; tekrar gönderim yapılmadı. PR #22 ve #23 main dalına birleştirildi. Main referansı cac06977943f95adf7e92ff0e5ab1191b9459ebc. Merge sonrası CI #54 başarılı (test, Chromium, Firefox). v1.1-teslim.2 bu main commit’ini gösterir. Bu belge düzeltmeleri ayrı PR ile sunulur; mevcut etiketler değişmez. Yeni nihai etiket ancak düzeltme PR’sinin merge işleminden sonra oluşturulabilir.
> Aşağıdaki önceki aşama ve inceleme kayıtları tarihseldir; eski bekleyen işlemler güncel yapılacaklar listesi değildir.

# Güncel nihai karar

İki işveren 12.12.2026 ortak beyanıyla KABUL verdi. Yeni bağımsız test yapılmadı; 5 Pass/0 Fail/0 Blocked/0 Not Run korundu. Önceki koşullar kabulü engellemeyen teknik takiplerdir. Onay: Evidence/Isveren-Final-20261212/Nihai_Kabul_Kaydi.md

## Tarihsel Koşullu Kabul karşılığı

# Koşullu kabul karşılığı ve geliştirici yanıtı

## Karar ve sürüm

12.12.2026 tarihli bağımsız rapor **Koşullu Kabul** kararı verdi. Beş manuel senaryo **5 Pass / 0 Fail / 0 Blocked / 0 Not Run**. İncelenen kaynak `881e8f362557131e1dd1f9be2fd8e1003f57c320`. Önceden gönderilen manifest `99fcd35135fca4b2cf7d5556f227618b34bd02b9` kaynağını bildiriyor. Her iki commit'te `03_Application` ağacı `00549448bb0f72c89696b6ca0f052e50084b43ed` ve bu dizindeki Git diff'i boş. Aday ve manifest commit'leri farklı, test edilen uygulama içeriği eşdeğer.

Güncel adayın uygulama ağacı `48d6b70de2189302948b318a79f87be2609d11b1`. Fark STARTTLS/SSL yapılandırma kontrolü, doğrulama posta metni, yerel ortam başlatıcısı ve test/ölçüm dosyalarıyla sınırlı. Beş AC'nin ilgili rezervasyon, randevu ve oda kapatma kodunda değişiklik görünmüyor. Bağımsız beş Pass sonucu test edilen eski ağaçta kayıtlıdır. Güncel ağaç için beş AC ve 21 doğrulama/SMTP senaryosu **26/26 Pass**, Edge/Chromium kayıt ve posta doğrulama akışı **1/1 Pass**, yerel yapılandırma **3 Pass / 1 POSIX Skip**. SMTP taşıma regresyonu mock kullanır. [Doğrulama ve anonim kanıt](Evidence/UAT-20261212/verified-uat.json).

## Koşullu kabul maddeleri

| Madde | Mevcut geliştirici kanıtı | İşverenden kalan teyit |
|---|---|---|
| NFR-04/BG-02 bağımsız ilk kullanım | Beş ilk kullanıcı, üç görevde 5/5, 180 sn altında ve yardımsız. Hata adedi ölçülmedi. [Katılımcı kaydı](DEGERLENDIRME_KAYDI.md) | Bağımsız ilk kullanım ölçümü ve sonucunun kabulü. Destekli UAT-05 bu ölçüme dahil edilemez. |
| Firefox | Güncel uygulama ağacında geliştirici CI 20/20. [CI](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/actions/runs/48982269583) | Ekip kanıtının yeterli olup olmadığı veya bağımsız Firefox koşusu. |
| PostgreSQL ve eş zamanlılık | Geliştirici CI 197 Pass, 3 Skip. [CI](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/actions/runs/48982269583) | Bağımsız PostgreSQL eş zamanlılık kanıtı veya ekip kanıtına açık kabul. |
| Performans | İzole yükte 20 kullanıcı, 30 oda, 1.000 kayıt, 309,6 sn, p95 takvim 91 ms ve rezervasyon 240 ms. [Tarihli yük koşusu](../05_Dynamic_Testing/Evidence/Final/Performance/summary.json) | Bağımsız kapsam teyidi veya tarihli ölçümün yeterli olduğunun kabulü. |
| Veri kalıcılığı | Geliştirici yeniden başlatma ve kalıcılık kanıtı. [Kalıcılık kaydı](../05_Dynamic_Testing/Evidence/Final/persistence.json) | Bağımsız yeniden başlatma kontrolü veya mevcut kanıtın kabulü. |
| Gerçek SMTP | Gmail teslimi, bağlantı ve öğrenci girişi 5e9286e ağacında kullanıcı teyidiyle geçti. Güncel mock taşıma ve tarayıcı regresyonu geçti. [Gmail kanıtı](../05_Dynamic_Testing/Evidence/Final/gmail-real-confirmed.json) | Güncel aday üzerinde bağımsız gerçek SMTP/HTTPS kontrolü veya mevcut kullanıcı teyidinin kabulü. |
| UAT-02 ve UAT-03 kanıt sınırı | Özgün koşulların iki ilgili AC testi güncel adayda geçti. | UAT-02 istek zaman damgası, UAT-03 talep öncesi form görüntüsü gerekiyorsa bağımsız tamamlayıcı kanıt. |
| UAT-05 oda kapatma | İki iptal AC regresyonu geçti. Manuel akışta ChatGPT desteği alındı. Önizleme sayısı doğrulanmadı ve oda yeniden açılmadı. | Önizleme ve yeniden açma ayrı test edilmeli. Görünürlük iyileştirmesi uygulanırsa destek almadan tekrar denenmeli. |
| CR-03 | Özgün UAT PDF s.18'de 12.12.2026 tarihli işveren onay beyanı var. | İmzalı belge sunulmadı. Bütünleşik SRS v1.0 ve Requirements Review kapanışı hâlâ bekleniyor. |

Değerlendiricinin koşullu kabulü geçerlidir. İşveren koşulları kapatmadan ve yeni karar vermeden **Tam Kabul** kaydedilmez.

## Yönetici geri bildirimi ve karar

**UAT-UX-01, iyileştirme önerisi.** Oda kapatma eyleminin Eylem menüsünde bulunması ilk kullanımda keşfi zorlaştırdı. Geliştirici kararı, bu geri bildirimi görünürlük iyileştirmesi olarak kaydetmek ve kabul koşullarını değiştirmeden işverenle önceliklendirmek. Kapsam yalnız eylemin adını ve yerini daha anlaşılır kılmakla sınırlı. İş kuralı, rol yetkisi ve toplu iptal davranışı korunacak. Onay sonrası başarı ölçütü, yönetici rolündeki kişinin eylemi yardım almadan bulabilmesi ve iki rezervasyonla önizleme/iptal kontrolünü tamamlayabilmesi. Bu PR'da arayüz değişikliği uygulanmadı.

## İşverene sunulacak yanıt

Merhaba, beş manuel senaryonun sonucunu, kanıt sınırlılıklarını ve 12 Aralık tarihli Koşullu Kabul kararınızı test edilen sürümle birlikte kayda aldık. Oda kapatma eyleminin bulunabilirliğini iyileştirme önerisi olarak açtık. Güncel uygulamada beş kabul kriterinin otomatik regresyonu ile doğrulama ve SMTP taşıma kontrolleri geçti. Bunları bağımsız test sonuçlarından ayrı raporladık. Kapanış tablosundaki mevcut ekip kanıtlarının hangilerini yeterli gördüğünüzü, hangileri için bağımsız yeniden test istediğinizi ve varsa SRS v1.0 ile gereksinim inceleme kapanış belgelerini paylaşabilir misiniz?
