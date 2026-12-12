# Nihai teslim takibi

## Kanıtı doğrulanan işler

- 12 Aralık 2026 ana dal adayı `1ec36f02475775aa686035b66323abeffed64936`, [CI koşusu](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/actions/runs/48977094492) ve incelenen ZIP manifesti birbiriyle eşleşiyor. Uygulama ağacı `48d6b70de2189302948b318a79f87be2609d11b1`. Denetim dalı bu kaynaktan açıldı. PR'ın kendi kontrolleri GitHub'da izlenir.
- Beş ilk kullanım sonucu, kaynak sınırları ve önceki teyitsiz kayıtlar [katılımcı kaydında](06_Validation/DEGERLENDIRME_KAYDI.md) ve [NFR-04 raporunda](06_Validation/NFR04_Kullanilabilirlik_Raporu.md) belgeli.
- [Gmail teyidi](05_Dynamic_Testing/Evidence/Final/gmail-real-confirmed.json) kullanıcı bildirimiyle teslim, bağlantı doğrulaması ve girişin geçtiğini gösteriyor.
- [Zeynep'in kişisel inceleme notu](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/pull/3#issuecomment-7651934640) ile [Dilara'nın PR #4 onayı](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/pull/4#pullrequestreview-6306909030) raporlarda kayıtlı.
- GitHub API'sine kimlik bilgisi olmadan yapılan istek 200 ve public döndürdü. Hoca için ayrı depo daveti gerekmiyor. Hocanın bağlantıyı açtığına dair kayıt bulunmuyor.

| Referans | Commit | Rol |
|---|---|---|
| `v1.0` | `61ced3e` | Tarihsel ilk sürüm |
| `v1.1` | `5927b26` | Tarihsel etiket |
| `v1.1-teslim` | `a1699de` | Kullanılabilirlik eklenmiş ara paket |
| `v1.1-teslim.1` | `1ec36f0` | Son incelenen ZIP ve ana dal temeli |

Teslimde depo, mevcut `v1.1` etiketi ve güncel paket SHA'sını açıkça belirtin. Yeni denetim PR'ı ana dala alındığında teslim için o birleşimin SHA'sı ve CI sonucu kullanılmalıdır.

## Açık işlemler

1. Bağımsız beş UAT sonucu 5 Pass ve karar Koşullu Kabul olarak kaydedildi. [Kapanış tablosu](06_Validation/UAT_GELISTIRICI_YANITI.md) için işveren teyidi gerekiyor.
2. CR-03 tarihli onay beyanı rapor s.18'de kayıtlı. Onaylı SRS v1.0 ve Requirements Review kapanış kaydı bekleniyor.
3. Ekibin teslim kanalında final gönderimi ve 17 Aralık canlı sunumu.

Görev başına hata adedi ölçülmedi. İlk plan ve kodun aynı ilk commit'te görünmesi tarihsel süreç sapması olarak denetimde yer alıyor. [Denetim ve puanlama](FINAL_AUDIT_REPORT.md).

## Canlı sunum

İzole demo veritabanını açın. Öğrenciyle rezervasyon ve randevu talebi oluşturun, akademisyenle talebi onaylayın. Canlı bir testi çalıştırıp başarılı CI sonucunu ve BUG-01 önce/sonra kanıtını gösterin. Ardından iki öğrenci kendi katkısını ve kalite metriklerini açıklasın. [Demo kurulumu](DEMO_DATA.md).
