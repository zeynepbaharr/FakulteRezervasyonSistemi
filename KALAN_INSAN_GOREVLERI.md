# Kalan insan görevleri

1. **İşveren onay kanıtı ve SRS v1.0:** E-posta doğrulaması görüşmesinin gerçek tarih/katılımcı/imza veya mesajını CR-03 alanına ekleyin. İşveren özgün v0.1 ile CR-03 revizyonunu inceleyip gerçek onaylı v1.0 dosyasını üretmeli; mevcut teknik etiketler yeniden adlandırılmamalı. Kanıt: gerçek belge/mesaj ve tarih.
2. **Gerçek SMTP/HTTPS yapılandırması:** Mevcut, yetkili posta hizmetinin host/port/TLS/gönderen ve gerekiyorsa parolasını ortamda tanımlayın; PUBLIC_APP_URL ve HTTPS kökünü ayarlayın. Satın alma veya depoya sır ekleme yok. Sentetik deneme adresine gerçek teslimi ve hata durumunu kontrol edin; tokeni kanıtta gizleyin. Gerçek veriye migration öncesinde veri yedeği/plan/staging geçişi yapılmalı. Bu oturumda gerçek SMTP bilgisi verilmedi.
3. **Beş katılımcılı kullanılabilirlik:** Uygulamayı ilk kez kullanan beş kişiye rezervasyon, iptal ve randevu görevlerini yardımsız verin. Her görev ≤180 saniye/başarı/hata/geri bildirim kaydedin; üç ana görevin her birinde ≥4/5 hedefini ölçün. E-posta doğrulamayı ek dördüncü görev olarak ayrı kaydedin; ana eşiklerle karıştırmayın. Gerçek kişisel veri yerine K01–K05 kullanın. Kanıt: boş formun gerçek ölçümlerle doldurulması ve test edilen commit.
4. **Bağımsız UAT:** Ders sorumlusunun eşleştirdiği grup mevcut beş kabul senaryosunu ve CR-03 ekini çalıştırmalı; sonuç/kanıt/kararı kendi adına doldurmalı. Otomatik tarayıcı sonuçları bağımsız kabul değildir.
5. **Karşılıklı insan incelemesi ve katkı beyanı:** İki ekip üyesi gerçek hesaplarıyla birbirinin PR'ını incelemeli; bulgu/yanıt/kapanış bağlantıları ve gerçek bireysel katkılar kaydedilmeli. AI'nin ürettiği çalışma insan katkısı/incelemesi gibi beyan edilmemeli.
6. **Paylaşım ve ders teslimi:** Kullanıcı incelemesinden sonra push için açık onay verilmeli; uzak CI gerçek koşusu izlenmeli. Ders sorumlusu erişimi ve teslim edilecek gerçek SHA doğrulanmalı. Bu çalışma push/merge/force push yapmaz; mevcut etiketleri değiştirmez.

Bu liste otomasyonla yapılabilecek geliştirmeleri insan görevi diye ertelemez. Akademik/kurumsal logo izni doğrulanmadığından uygulama izin gerektirmeyen tipografik kimliği kullanır; logo kullanmak zorunlu bir teslim engeli değildir.

### İşveren onay kaydı

- İncelenen belge ve sürüm: …
- Madde ve kapsam (ör. CR-03): …
- İşveren temsilcisi ve tarih: …
- Karar (onay / koşullu onay / ret) ve gerekçe: …
- Tarihli mesaj, imzalı belge veya Issue bağlantısı: …
- Onaylı SRS dosyasının yolu ve sürümü: …

Bu alanların boş olması işveren onayının henüz belgelenmediğini gösterir.
