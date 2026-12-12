# NFR-04 Kullanılabilirlik Testi Raporu

## Güncel katılımcı sonuçları — 12 Aralık 2026

Telefon test ortamında uygulamayı ilk kez kullanan beş katılımcı için ekip tarafından bildirilen ölçümler [yürütme kaydında](DEGERLENDIRME_KAYDI.md#nfr-04-kullanılabilirlik-ölçümü) yer alır. Test edilen uygulama `13e8b08acc68b338844c3136bf0f49c9c3582cd0` sürümüdür. Zamanlama öğrenci girişinden sonra, görev başına ayrı yapıldı.

| Görev | Yardımsız ve 180 saniye içinde | Ortalama | En uzun |
|---|---:|---:|---:|
| Oda rezervasyonu | 5/5 | 17,2 sn | 20 sn |
| Rezervasyon iptali | 5/5 | 8,6 sn | 12 sn |
| Akademisyen randevusu talebi | 5/5 | 28,4 sn | 35 sn |

Üç görev, görev başına en az 4/5 başarı eşiğini karşıladı. K01, rezervasyon alanını yeterince ayırt edici bulmadı. K02–K05 sorun bildirmedi. Görev başına hata sayısı ve ayrı oturum zamanı bildirilmedi. K00 otomatik kontrolü ve tekrar kullanım oturumları insan ölçümüne eklenmedi.

## Önceki otomatik koşu ve teyitsiz bildirimler

Aşağıdaki bölümler tarihsel kanıttır. Güncel ilk kullanım sonucu yukarıdaki ölçümleri kullanır.

**Tarih:** 12.12.2026  
**Uygulama:** Fakülte Çalışma Odası ve Akademisyen Randevu Sistemi  
**Sürüm:** c326d68d5108258ec09d97744393ddfc558eff0d  
**Sonuç:** Otomatik arayüz akışları başarılıdır. Bildirilen katılımcı süreleri her görevde 5/5 oranında 180 saniyenin altındadır. İlk kullanım ve yardımsız tamamlama koşulları teyit edilmediği için kesin NFR-04 kabulü bekler.

## Gereksinim ve kabul koşulu

SRS v0.1 NFR-04, uygulamayı ilk kez kullanan en az beş kişiden en az dördünün rezervasyon, iptal ve randevu görevlerinin **her birini** en fazla 180 saniyede yardımsız tamamlamasını ister. Her görev ayrı değerlendirilir. Üç görevin toplamına veya tüm işlemlerin ortalama süresine göre karar verilmez. Koşul, her görev için en az 4/5 (%80) başarıdır.

180 saniye içinde tamamlanan ve yardım alınmayan görev başarılıdır. Tamamlanamayan, süreyi aşan veya yardım gerektiren görev başarısızdır. Henüz yapılmamış görev “Yürütülmedi” kalır; sıfır saniye veya başarısız sonuç verilmez.

## Test ortamı ve yöntem

Uygulama http://127.0.0.1:8000/ adresinde, 1366 × 768 ekran boyutunda Chrome ile kullanıldı. Kurgusal öğrenci hesabıyla beş ayrı arayüz tekrarı yapıldı. A01–A05 birer otomatik tekrardır; beş farklı insanı temsil etmez. Katılımcı isimleri bu sonuçlarla eşleştirilmedi.

Testte veritabanına veya uygulama API'sine doğrudan erişilmedi. Giriş, menüler, oda kartları, tarih/saat seçimi, formlar ve iptal onayı kullanıldı. Hazırlıkta kurgusal akademisyen hesabıyla arayüzden gelecek beş gün için ofis saatleri açıldı. Her tekrarda öğrenci aynı odada yeni bir rezervasyon yaptı, yalnız bu rezervasyonu iptal etti ve uygun gün için görüşme talep etti. Başka kayıtlar silinmedi. Randevu başarısı “Talep edildi” durumudur; akademisyen onayı görev kapsamında değildir.

Süre, görevin başlangıç ekranından ilk eylemden hemen önce başlatıldı; başarı mesajı/durum görünür olduğunda durduruldu. Giriş ve ofis saati hazırlığı süreye dahil edilmedi. Rezervasyonun başlangıcı oda listesi; iptalin başlangıcı önceki görevin sonunda açık olan Rezervasyonlarım; randevunun başlangıcı iptal sonrası ekrandır. İptal onayını kabul etme adımı ölçüme dahildir. Ölçümler araçla hızlıca yapılan bilinen adımlardır; insanın ekranı anlamak ve seçim yapmak için harcayacağı süreyi içermez.

## Otomatik arayüz sonuçları

- **A01:** Rezervasyon 0.432 sn (Başarılı); İptal 0.080 sn (Başarılı); Randevu 0.314 sn (Başarılı).
- **A02:** Rezervasyon 0.314 sn (Başarılı); İptal 0.107 sn (Başarılı); Randevu 0.303 sn (Başarılı).
- **A03:** Rezervasyon 0.266 sn (Başarılı); İptal 0.082 sn (Başarılı); Randevu 0.300 sn (Başarılı).
- **A04:** Rezervasyon 0.298 sn (Başarılı); İptal 0.077 sn (Başarılı); Randevu 0.316 sn (Başarılı).
- **A05:** Rezervasyon 0.296 sn (Başarılı); İptal 0.089 sn (Başarılı); Randevu 0.289 sn (Başarılı).

Görev bazında başarı oranları:

- **Rezervasyon:** 5/5 (%100); ortalama 0.321 sn, en uzun 0.432 sn.
- **İptal:** 5/5 (%100); ortalama 0.087 sn, en uzun 0.107 sn.
- **Randevu:** 5/5 (%100); ortalama 0.304 sn, en uzun 0.316 sn.

Bu sonuçlar görevlerin arayüzden işlevsel olarak tamamlanabildiğini gösterir. Otomatik testteki %100 oran, NFR-04'te istenen insan başarısı oranı değildir.

[Ölçüm kaydı](Evidence/NFR04-20261212/automatic-results.json), [çalıştırma çıktısı](Evidence/NFR04-20261212/automatic-run.txt) ve aynı klasördeki görev sonu ekran görüntüleri birlikte saklanır. Kullanılan tarayıcı sürümü ölçüm kaydındadır. Uygulama kodu değiştirilmedi.

## Arayüz gözlemleri

- Rezervasyon tamamlandığında numara ve başarı mesajı, iptalden sonra durum, randevuda talep durumu görülebildi. Engelleyici hata gözlenmedi.
- Rezervasyon akışında oda seçimi, tarih için “Göster”, saat seçimi ve kayıt adımları var. Takvim tarihi ile rezervasyon formunun ayrı tarih alanları ilk kullanımda karıştırılabilir; bu bir gözlem riskidir, katılımcının zorlandığına ilişkin ölçüm değildir.
- Oda listesindeki geniş filtre alanı, oda kartlarının aşağıda kalmasına yol açabiliyor. Katılımcıların kartlara ulaşmak için kaydırma gereksinimi gözlenmeli.
- İptal akışı liste düğmesi ve onaydan oluşuyor. Bu denemede liste zaten açıktı; ana sayfadan geçmişi bulma süresi ölçülmüş sayılmaz.
- Randevu için akademisyen listesi, akademisyen, gün/saat ve konu seçimi gerekiyor. Çok sayıda tarih/saat olduğunda doğru günü bulma süresi insan testinde özellikle kaydedilmeli.

Bu gözlemler üzerine arayüz veya iş kuralları değiştirilmedi.

## Kullanıcı tarafından bildirilen katılımcı süreleri

12.12.2026 tarihinde kullanıcı beş kişi için aşağıdaki süreleri iletti. Bu tarih test tarihi olarak doğrulanmış değildir. Test edilen sürüm, ilk kullanım, yardımsızlık ve geri bildirim bilgileri henüz iletilmedi. Kişisel isimler depoya yazılmadı; K01–K05 kullanıcı tarafından belirtilen sırayı izler.

- K01: rezervasyon 42 sn; iptal 18 sn; randevu 56 sn. Geri bildirim iletilmedi.
- K02: rezervasyon 35 sn; iptal 14 sn; randevu 48 sn. Geri bildirim iletilmedi.
- K03: rezervasyon 58 sn; iptal 23 sn; randevu 72 sn. Geri bildirim iletilmedi.
- K04: rezervasyon 47 sn; iptal 19 sn; randevu 63 sn. Geri bildirim iletilmedi.
- K05: rezervasyon 81 sn; iptal 32 sn; randevu 95 sn. Geri bildirim iletilmedi.

Ortalamalar: 52,6 / 21,2 / 66,8 saniye. Süre ölçütüne uyan kayıtlar her görevde 5/5 (%100). Bu oran yardımsızlık şartının doğrulandığı anlamına gelmez. NFR-04 sonucu koşul teyidi bekliyor; eski “hiç süre yok” ifadesi bu yeni bildirimle güncellenmiştir.

## Gözlemci için uygulama adımları

1. [Kayıt formunu](NFR04_Kayit_Formu.html) tarayıcıda açın. Sürüm, gözlemci ve katılımcı kodunu girin. Adları içeren özel kopya `/private/tmp/isubu-ui-review/nfr04_katilimci_formu.html` konumundadır; proje deposuna kişisel isimler eklenmedi.
2. Katılımcıya kendisine ayrılmış, kullanıma hazır öğrenci hesabını verin. Giriş ve hazırlık görevlere dahil değildir. Her katılımcı için yeterli kota ve aynı akademisyenden aynı gün bekleyen/onaylı başka randevu bulunmadığı önceden kontrol edilmeli. Mevcut özel demo hesabının beş otomatik talebi insan testiyle karıştırılmamalı; insan oturumları ayrı hesap/günlerle hazırlanmalı.
3. Tarayıcıyı başlangıç ekranına getirin, görevi okuyun ve “Başlat”a basın. Katılımcıya hangi düğme/menüyü seçeceğini söylemeyin. Görev cümlesi: “Uygun bir odada rezervasyon yap.”
4. Başarı mesajı görünür olduğunda “Tamamlandı”ya basın. Ardından “Yaptığın rezervasyonu iptal et.” görevini aynı biçimde yürütün. İptal için başlangıca en az 60 dakika kalan kayıt kullanılmalı.
5. Son görev: “Bir akademisyenden randevu talep et.” Talebin listede görünmesiyle süre durdurulur. Sadece bir saat seçmek tamamlanma değildir.
6. Tamamlanamayan görevde ilgili düğmeyi kullanın. Form 180 saniyede başarısız kayıt yapar. Yardım verildiyse kutuyu işaretleyin. Teknik kesintiyi not edin; geçersiz oturumun yeniden ölçümünü ilk denemeyi silmeden gerekçelendirin.
7. Üç görevden sonra **“Kullanırken zorlandığın bir yer oldu mu?”** sorusunu sorun. Yanıtı olduğu gibi kaydedin; yorum eklemeyin.
8. Anonim sonuçları indirin. Form tarayıcıda yerel saklar; cihaz/tarayıcı değiştirmeden önce indirmek gerekir. Aynı görev için tekrar ölçüm ayrı kaydedilir; özet ilk kaydı kullanır. Gerçek sonuç dosyasını otomatik ölçüm dosyasının üzerine yazmayın.

Kayıt formu süreyi, yardımı, hata sayısını, notu, sürümü, sonucu ve geri bildirimi tutar. Beş kayıt tamamlanmadan kabul sonucu üretmez. Formun sayaç ve yardım verildiğinde başarısızlık davranışı ayrı denemede kontrol edildi; bu deneme verileri insan sonucu sayılmadı.

## NFR-04 değerlendirmesi

**Karar: Kısmi kanıt; kesin kabul için koşul teyidi bekleniyor.** Bildirilen 15 sürenin tamamı 180 saniye altında. Beş kişinin ilk kullanıcı olduğu, üç görevi başarıyla ve yardım almadan tamamladığı, test tarihi/sürümü ve gerçek geri bildirimler kayıt altına alındığında her görevde en az 4/5 şartı kesin değerlendirilebilir. Şu an yalnız süre bakımından 5/5 sonuç vardır. Otomatik sonuçlar ayrı kalır; insan koşulları uydurulmaz.
