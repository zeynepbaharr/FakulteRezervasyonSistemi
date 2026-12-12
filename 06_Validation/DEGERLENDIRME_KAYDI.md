> Güncel teslim notu: 12.12.2026 güncel durum: işverenlerin ortak nihai kararı Kabul. SRS v1.0, RR-01–RR-05 ve CR-03 onaylıdır. Bağımsız UAT 5 Pass / 0 Fail / 0 Blocked / 0 Not Run; yeniden değerlendirmede yeni bağımsız test yapılmadı. Gerçek Gmail teslimi, doğrulama ve öğrenci girişi teyit edildi; tekrar gönderim yapılmadı. PR #22 ve #23 main dalına birleştirildi. Main referansı cac06977943f95adf7e92ff0e5ab1191b9459ebc. Merge sonrası CI #54 başarılı (test, Chromium, Firefox). v1.1-teslim.2 bu main commit’ini gösterir. Bu belge düzeltmeleri ayrı PR ile sunulur; mevcut etiketler değişmez. Yeni nihai etiket ancak düzeltme PR’sinin merge işleminden sonra oluşturulabilir.
> Aşağıdaki önceki aşama ve inceleme kayıtları tarihseldir; eski bekleyen işlemler güncel yapılacaklar listesi değildir.

# Bağımsız kabul ve kullanılabilirlik yürütme kaydı

**Sürüm veya commit** …  
**Test tarihi ve ortam** …  
**Ders sorumlusunun eşleştirdiği grup** …

## Bağımsız kabul

Güncel görevler [özgün kabul kriterleri karşılaştırmasında](UAT_SENARYO_KARSILASTIRMASI.md) yer alır. UAT-01 için iki saat ve iki dilim, UAT-02 için tam 60 dakika, UAT-03 için yarın 14.20 ve tam 10 karakter, UAT-05 için iki rezervasyon kullanılır.

Senaryolar 12.12.2026 tarihinde 881e8f3 üzerinde yürütüldü. Özgün rapora göre karar Koşullu Kabul. Ayrıntılı sınırlılıklar ve geliştirici yanıtı [kapanış kaydında](UAT_GELISTIRICI_YANITI.md) yer alır.

| Senaryo | Kabul kriteri | Gözlenen sonuç | Pass / Fail | Kanıt | Geri bildirim |
|---|---|---|---|---|---|
| UAT-01 | AC-04.1 | 14.00–16.00 rezervasyonu Aktif, numarası görünür, 14.00 ve 15.00 dilimleri Dolu. | Pass | M-01–M-04 ve salt okunur SQLite JSON. | Manuel tarayıcı boyutu teyit edilmedi. |
| UAT-02 | AC-05.1 | Sabit saat 15.00 iken 16.00 başlangıçlı kayıt iptal edildi, iki dilim Müsait. | Pass | M-05–M-07 ve SQLite TXT. | İptal isteğinin ayrı zaman damgası mevcut değil. Sabit saat ve oturum bitiş kaydı destekliyor. |
| UAT-03 | AC-07.1 | 14.20 için 10 karakterlik talep oluştu, istenen durum ve doluluk doğrulandı. | Pass | M-08–M-09 ve SQLite TXT. | Talep öncesi form görüntüsü yok. |
| UAT-04 | AC-08.1 | Onay durumu akademisyen geçmişinde ve öğrenci listesinde görüldü. | Pass | M-10–M-12 ve salt okunur SQLite JSON. | Tarihli değerlendirici beyanı ve sonradan eklenen ekranlar kullanıldı. |
| UAT-05 | AC-09.3 | Oda kapatıldı ve iki kayıt yönetici tarafından iptal edildi. Doluluk kalmadı. | Pass | M-13–M-16 ve salt okunur SQLite JSON. | Eylemi bulmak için ChatGPT desteği alındı. Önizlemedeki sayı doğrulanmadı ve oda yeniden açılmadı. |

**Karar** Koşullu Kabul. Bağımsız kullanılabilirlik ve bazı teknik koşullar açık.

**Değerlendirici beyanı** 12.12.2026, imzalı belge sunulmadı.

**Geliştirici yanıtı** [Yanıt taslağı ve kapanış tablosu](UAT_GELISTIRICI_YANITI.md).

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
