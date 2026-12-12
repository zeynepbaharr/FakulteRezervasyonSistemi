> Güncel teslim notu: 12.12.2026 güncel durum: işverenlerin ortak nihai kararı Kabul. SRS v1.0, RR-01–RR-05 ve CR-03 onaylıdır. Bağımsız UAT 5 Pass / 0 Fail / 0 Blocked / 0 Not Run; yeniden değerlendirmede yeni bağımsız test yapılmadı. Gerçek Gmail teslimi, doğrulama ve öğrenci girişi teyit edildi; tekrar gönderim yapılmadı. PR #22 ve #23 main dalına birleştirildi. Main referansı cac06977943f95adf7e92ff0e5ab1191b9459ebc. Merge sonrası CI #54 başarılı (test, Chromium, Firefox). v1.1-teslim.2 bu main commit’ini gösterir. Bu belge düzeltmeleri ayrı PR ile sunulur; mevcut etiketler değişmez. Yeni nihai etiket ancak düzeltme PR’sinin merge işleminden sonra oluşturulabilir.
> Aşağıdaki önceki aşama ve inceleme kayıtları tarihseldir; eski bekleyen işlemler güncel yapılacaklar listesi değildir.

# UAT senaryoları ve özgün kabul kriterleri

Kaynak, işverenin `Fakülte Çalışma Odası ve Akademisyen Randevu Sistem Gereksinimleri.docx` belgesindeki kabul kriteri satırlarıdır. Yeni bağımsız rapor, özgün koşulları 881e8f3 üzerinde yürüttü. Beş senaryo Pass. Karar Koşullu Kabul.

| Senaryo | Özgün işveren koşulu ve beklenen | Önceki paket farkı | Güncel sonuç |
|---|---|---|---|
| UAT-01 / AC-04.1 | Aktif rezervasyonu olmayan öğrenci, yarın 14.00–16.00 müsait oda. 14.00 başlangıçlı **iki saatlik** bireysel rezervasyon. Numara, Aktif durum ve iki Dolu dilim. | Önceki senaryo **bir saat** ve tek dilim bekliyordu. | Pass |
| UAT-02 / AC-05.1 | Başlamasına **tam 60 dakika** kalmış Aktif rezervasyonu iptal et. İptal Edildi ve dilimler Müsait. | Önceki senaryo en az 60 dakika diyordu. | Pass |
| UAT-03 / AC-07.1 | Yarın 14.20 müsait dilim. **Tam 10 karakterlik** konuda talep. Talep Edildi ve dilim Dolu. | Önceki senaryo herhangi bir uygun dilim ve 10–200 karakter kullanıyordu. | Pass |
| UAT-04 / AC-08.1 | Akademisyen bekleyen talebi onaylar. Onaylandı durumu öğrencinin listesinde görünür. | Çekirdek eşleşir. Diğer akademisyenin yetkisi ayrı negatif kontroldür. | Pass |
| UAT-05 / AC-09.3 | Yarın için **iki Aktif rezervasyonu** olan odayı kapat. Oda Kapalı ve iki kayıt Yönetici Tarafından İptal olur. | Önceki metin sabit sayı vermiyordu ve ilave önizleme/vazgeçme adımları içeriyordu. | Pass |

Gönderildiği ekip tarafından bildirilen arşivin kaynak commit'i `99fcd35135fca4b2cf7d5556f227618b34bd02b9`, SHA256 değeri `5207eb4d92c16ad5240653d1966ad525c40056865a735735bc1d6cd2ee862e02`. Gönderim tarihi doğrulanmadı. [Orijinal manifest](../05_Dynamic_Testing/Evidence/Final/uat-original-manifest.json). [Gönderilen metin](UAT_PAKETI.md) değiştirilmedi. Arşivin kendisi bu çalışma ortamında yeniden gönderilmedi.

Otomatik AC karşılıkları ilgili özgün koşullar için teknik kanıttır. Bağımsız UAT **5 Pass, 0 Fail, 0 Blocked, 0 Not Run**. Karar ve kanıt sınırları [kapanış kaydında](UAT_GELISTIRICI_YANITI.md). CR-03 kontrolü ayrı ek senaryodur.
