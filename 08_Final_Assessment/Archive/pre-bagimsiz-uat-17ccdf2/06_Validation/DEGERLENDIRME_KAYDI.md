# Bağımsız kabul ve kullanılabilirlik yürütme kaydı

**Sürüm veya commit** …  
**Test tarihi ve ortam** …  
**Ders sorumlusunun eşleştirdiği grup** …

## Bağımsız kabul

Güncel görevler [özgün kabul kriterleri karşılaştırmasında](UAT_SENARYO_KARSILASTIRMASI.md) yer alır. UAT-01 için iki saat ve iki dilim, UAT-02 için tam 60 dakika, UAT-03 için yarın 14.20 ve tam 10 karakter, UAT-05 için iki rezervasyon kullanılır.

Senaryo adımları ve beklenen sonuçlar [UAT formunda](UAT_Report.pdf). Değerlendirici grup her senaryoyu sentetik hesaplarla çalıştırır. Her kanıtta senaryo ID, tarih ve sürüm bilgisi bulunur.

| Senaryo | Kabul kriteri | Gözlenen sonuç | Pass / Fail | Kanıt | Geri bildirim |
|---|---|---|---|---|---|
| UAT-01 | AC-04.1 | | Yürütülmedi | | |
| UAT-02 | AC-05.1 | | Yürütülmedi | | |
| UAT-03 | AC-07.1 | | Yürütülmedi | | |
| UAT-04 | AC-08.1 | | Yürütülmedi | | |
| UAT-05 | AC-09.3 | | Yürütülmedi | | |

**Kabul, koşullu kabul veya ret kararı ve gerekçesi** …  
**Değerlendirici onayı ve tarih** …  
**Geliştirici ekibin yanıtı ve varsa GitHub Issue** …

## NFR-04 kullanılabilirlik ölçümü

12.12.2026 güncellemesi. Beş ilk kullanım oturumunun sonuçları aşağıda ve [NFR-04 raporunda](NFR04_Kullanilabilirlik_Raporu.md) yer alır.

Her katılımcıya sentetik bir öğrenci hesabı verin. Randevu için müsait ofis saati, iptal için de başlangıcına en az 60 dakika bulunan bir kayıt hazırlayın. İlk kez kullanan beş kişiye aşağıdaki görevleri yönlendirmeden verin. Görev süresi görev okunduğunda başlar ve beklenen ekrana ulaşıldığında durur. Görev başına süreyi saniye cinsinden ve hata sayısını ayrı sütunlara yazın.

1. Bir çalışma odası ve saat seçip rezervasyon yapın. Rezervasyon numarasını bulun.
2. Rezervasyonu iptal edin. İptal durumunu bulun.
3. Bir akademisyenin müsait dilimini seçip görüşme konusuyla randevu isteyin. Talep durumunu bulun.

Her görev hücresine `süre / hata sayısı / yardımsız tamamlandı mı` bilgilerini yazın.

| Anonim katılımcı | Rezervasyon | İptal | Randevu | Geri bildirim |
|---|---|---|---|---|
| K01 | 17 sn / sayılmadı / evet | 6 sn / sayılmadı / evet | 25 sn / sayılmadı / evet | Çalışma odaları bölümünde rezervasyon yapacağı alanı yeterince ayırt edici bulmadı. |
| K02 | 20 sn / sayılmadı / evet | 10 sn / sayılmadı / evet | 32 sn / sayılmadı / evet | Zorlandığı bir yer olmadığını bildirdi. |
| K03 | 16 sn / sayılmadı / evet | 8 sn / sayılmadı / evet | 24 sn / sayılmadı / evet | Sorun bildirilmedi. |
| K04 | 18 sn / sayılmadı / evet | 7 sn / sayılmadı / evet | 26 sn / sayılmadı / evet | Sorun bildirilmedi. |
| K05 | 15 sn / sayılmadı / evet | 12 sn / sayılmadı / evet | 35 sn / sayılmadı / evet | Sorun bildirilmedi. |

| Başarı ölçütü | Rezervasyon | İptal | Randevu |
|---|---|---|---|
| En fazla 180 saniyede yardımsız tamamlayan kişi sayısı | 5 / 5 | 5 / 5 | 5 / 5 |

Üç görevin **her birini** en az dört kişi yardımsız ve en fazla 180 saniyede tamamlarsa NFR-04 karşılanır. Herhangi bir görevde eşik sağlanmazsa gözlenen engeli ve varsa takip kaydını ekleyin.

Bildirilen ölçümler NFR-04 ve BG-02 süre ve yardımsız tamamlama eşiğini karşılar. Ölçümler, 12 Aralık 2026'da bildirildi. Uygulama sürümü `13e8b08acc68b338844c3136bf0f49c9c3582cd0`, ayrı bir test veritabanı ve sentetik öğrenci hesaplarıyla açılan telefon test ortamında kullanıldı. Giriş süresi ölçüme dahil edilmedi. Katılımcı bazında ayrı oturum zamanı ve görev başına hata adedi bildirilmedi. Otomatik kontrol ve tekrar kullanım ölçümleri bu sonuca dahil edilmedi.
