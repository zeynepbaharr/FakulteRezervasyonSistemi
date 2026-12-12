# UAT senaryoları ve özgün kabul kriterleri

Kaynak, işverenin `Fakülte Çalışma Odası ve Akademisyen Randevu Sistem Gereksinimleri.docx` belgesindeki kabul kriteri satırlarıdır. Bu karşılaştırma yeni değerlendirici koşusuna hazırlıktır. Beş bağımsız senaryo için sonuç ve karar bekleniyor.

| Senaryo | Özgün işveren koşulu ve beklenen | Önceki paket farkı | Güncel sonuç |
|---|---|---|---|
| UAT-01 / AC-04.1 | Aktif rezervasyonu olmayan öğrenci, yarın 14.00–16.00 müsait oda. 14.00 başlangıçlı **iki saatlik** bireysel rezervasyon. Numara, Aktif durum ve iki Dolu dilim. | Önceki senaryo **bir saat** ve tek dilim bekliyordu. | Not Run |
| UAT-02 / AC-05.1 | Başlamasına **tam 60 dakika** kalmış Aktif rezervasyonu iptal et. İptal Edildi ve dilimler Müsait. | Önceki senaryo en az 60 dakika diyordu. | Not Run |
| UAT-03 / AC-07.1 | Yarın 14.20 müsait dilim. **Tam 10 karakterlik** konuda talep. Talep Edildi ve dilim Dolu. | Önceki senaryo herhangi bir uygun dilim ve 10–200 karakter kullanıyordu. | Not Run |
| UAT-04 / AC-08.1 | Akademisyen bekleyen talebi onaylar. Onaylandı durumu öğrencinin listesinde görünür. | Çekirdek eşleşir. Diğer akademisyenin yetkisi ayrı negatif kontroldür. | Not Run |
| UAT-05 / AC-09.3 | Yarın için **iki Aktif rezervasyonu** olan odayı kapat. Oda Kapalı ve iki kayıt Yönetici Tarafından İptal olur. | Önceki metin sabit sayı vermiyordu ve ilave önizleme/vazgeçme adımları içeriyordu. | Not Run |

Gönderildiği ekip tarafından bildirilen arşivin kaynak commit'i `99fcd35135fca4b2cf7d5556f227618b34bd02b9`, SHA256 değeri `5207eb4d92c16ad5240653d1966ad525c40056865a735735bc1d6cd2ee862e02`. Gönderim tarihi doğrulanmadı. [Orijinal manifest](../05_Dynamic_Testing/Evidence/Final/uat-original-manifest.json). [Gönderilen metin](UAT_PAKETI.md) değiştirilmedi. Arşivin kendisi bu çalışma ortamında yeniden gönderilmedi.

Otomatik AC karşılıkları ilgili özgün koşullar için teknik kanıttır. Ayrı değerlendirici sonucu, kanıtı ve kabul kararı gelene kadar bağımsız UAT durumu **0 Pass, 0 Fail, 0 Blocked, 5 Not Run** kalır. CR-03 kontrolü ayrı ek senaryodur.
