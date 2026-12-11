# Bağımsız kabul ve kullanılabilirlik yürütme kaydı

**Sürüm veya commit** …  
**Test tarihi ve ortam** …  
**Ders sorumlusunun eşleştirdiği grup** …

## Bağımsız kabul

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

12.12.2026 güncellemesi: K01–K05 süreleri NFR04_Kullanilabilirlik_Raporu.md ve Test_Cases.xlsx içinde kayıtlıdır. Bu form ilk kullanım/yardımsızlık/tarih/sürüm ve geri bildirim teyidi için kullanılır; ölçümler yokmuş gibi yeniden yazılmaz. Bağımsız UAT için yukarıdaki gerçek sonuçlar hâlâ Not Run.

Her katılımcıya sentetik bir öğrenci hesabı verin. Randevu için müsait ofis saati, iptal için de başlangıcına en az 60 dakika bulunan bir kayıt hazırlayın. İlk kez kullanan beş kişiye aşağıdaki görevleri yönlendirmeden verin. Görev süresi görev okunduğunda başlar ve beklenen ekrana ulaşıldığında durur. Görev başına süreyi saniye cinsinden ve hata sayısını ayrı sütunlara yazın.

1. Bir çalışma odası ve saat seçip rezervasyon yapın. Rezervasyon numarasını bulun.
2. Rezervasyonu iptal edin. İptal durumunu bulun.
3. Bir akademisyenin müsait dilimini seçip görüşme konusuyla randevu isteyin. Talep durumunu bulun.

Her görev hücresine `süre / hata sayısı / yardımsız tamamlandı mı` bilgilerini yazın.

| Anonim katılımcı | Rezervasyon | İptal | Randevu | Geri bildirim |
|---|---|---|---|---|
| K01 | | | | |
| K02 | | | | |
| K03 | | | | |
| K04 | | | | |
| K05 | | | | |

| Başarı ölçütü | Rezervasyon | İptal | Randevu |
|---|---|---|---|
| En fazla 180 saniyede yardımsız tamamlayan kişi sayısı | … / 5 | … / 5 | … / 5 |

Üç görevin **her birini** en az dört kişi yardımsız ve en fazla 180 saniyede tamamlarsa NFR-04 karşılanır. Herhangi bir görevde eşik sağlanmazsa gözlenen engeli ve varsa takip kaydını ekleyin.
