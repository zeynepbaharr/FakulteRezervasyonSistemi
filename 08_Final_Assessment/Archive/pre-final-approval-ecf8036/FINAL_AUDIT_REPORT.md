# Nihai teslim denetimi

## Sonuç

**Ekip içi rubrik tahmini 88/100.** Bu bir öğretim üyesi notu değildir. Denetim, 12 Aralık 2026 tarihli ana dal `1ec36f0`, o commit'in ZIP manifesti, özgün işveren belgesi ve 15 maddelik yönergeye dayanır. Kod, arayüz, CI yapılandırması ve tarihsel etiketler korunur.

## 15 zorunlu ölçüt

| No | Ölçüt | Tahmin | Kanıt ve açık nokta |
|---:|---|---:|---|
| 1 | Proje vizyonu ve SRS | 9/10 | CR-03 için tarihli işveren beyanı kaydedildi. Onaylı bütünleşik SRS v1.0 bekleniyor. |
| 2 | User Story, AC ve Use Case | 7/8 | Özgün US/AC/UC izlenebilir. UAT eşleşmelerindeki farklar düzeltildi. Gerçek kabul bekleniyor. |
| 3 | Gereksinim incelemesi | 2/5 | Bulgular ve karar alanları hazır. İşverenin tarihli review ve kapanışı bekleniyor. |
| 4 | Test planı ve risk | 6/7 | STP ve risk dosyaları hazır. İlk GitHub kaydı kodla aynı commit'te. |
| 5 | Test tasarımı ve senaryolar | 8/10 | EP, BVA, karar ve durum geçişi, negatif ve eş zamanlılık kanıtı mevcut. Bağımsız yürütme açık. |
| 6 | İzlenebilirlik | 5/5 | 112/112 kanıtlı kimlik. Özgün FR/NFR 23/23, CR-03 dâhil 26/26. İnsan ve teknik kaynaklar ayrı. |
| 7 | Çalışan uygulama | 5/5 | Django kaynak kodu, üç rol, migration, sentetik seed ve kurulum kılavuzu mevcut. |
| 8 | Statik analiz ve karşılıklı review | 10/10 | Ruff, LOC/CC/MI karşılaştırması, güvenlik taraması, karşılıklı inceleme ve son kişisel not mevcut. |
| 9 | Birim ve entegrasyon | 8/8 | En güncel PostgreSQL koşusu 21 birim + 176 entegrasyon Pass, 3 Skip. |
| 10 | Sistem ve fonksiyonel olmayan testler | 6/7 | İki tarayıcı, yük, kalıcılık, gerçek SMTP ve NFR-04 kanıtı var. Kullanılabilirlik hata adetleri ölçülmedi. |
| 11 | Bağımsız UAT | 4/5 | 881e8f3 üzerinde 5 Pass ve Koşullu Kabul. Kanıt sınırlılıkları ve bağımsız kapanış açık. |
| 12 | Hata yönetimi ve regresyon | 5/5 | Mevcut hata ve CI kayıtları Issue ile eşlendi. Retest ve en az beş regresyon için kanıt mevcut. |
| 13 | Test otomasyonu ve CI | 5/5 | Başarılı ve kontrollü/gerçek başarısız CI kayıtları, kapsam eşikleri ve çıktılar mevcut. |
| 14 | Kalite metrikleri ve sonuç | 5/5 | Pay ve paydalar güncellendi. Teknik ve bağımsız ölçümler ayrıldı. |
| 15 | Bireysel katkı ve sunum | 3/5 | Katkı ve AI beyanları ile inceleme kayıtları mevcut. 17 Aralık canlı sunumu bekleniyor. |

## Ölçümler ve paydalar

- PostgreSQL 197 Pass, 0 Fail, 3 Skip, 0 Blocked, 0 Not Run. Geçme oranı 197/197 = %100. SQLite 184 Pass, 0 Fail, 16 Skip. Geçme oranı 184/184 = %100. Skip oranları sırasıyla %1,5 ve %8.
- Chromium 20/20, Firefox 20/20. Aynı 20 sistem senaryosu iki tarayıcıda çalıştırıldı. Canlı Gmail teslimi, bağlantı doğrulaması ve giriş ayrı kullanıcı teyididir. [CI](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/actions/runs/48977094492), [Gmail kanıtı](05_Dynamic_Testing/Evidence/Final/gmail-real-confirmed.json).
- Kapsam satır 1133/1190 = %95,21, dal 229/272 = %84,19, ayrı AST deyim 1060/1111 = %95,41. Coverage.py satır ölçümü ayrı AST deyim sayımıyla aynı ölçü değildir. [Kapsam](05_Dynamic_Testing/Coverage_Report/smtp-final.json), [AST çıktısı](05_Dynamic_Testing/Evidence/Final/statement-ast.json).
- Requirements Coverage, yürütme kanıtı olan benzersiz FR/NFR sayısının özgün paydasına oranıdır. Özgün kapsam 23/23 ve CR-03 dâhil 26/26 = %100. RTM geniş kimlik seti 112/112, bunun 110'u teknik ve 2'si insan kanıtlı. Yalnız teknik özgün kapsam 22/23, CR-03 dâhil 25/26. [Güncel RTM sayımı](02_Test_Planning/Denetim_Traceability.json).
- Bağımsız UAT 5 Pass, 0 Fail, 0 Blocked, 0 Not Run. 12.12.2026 tarihli karar Koşullu Kabul. Bütünlük doğrulandı. Güncel aday üzerinde 26 Django Pass, 1 Edge/Chromium Pass, 3 yerel ayar Pass ve 1 POSIX Skip ayrı geliştirici sonuçlarıdır. [Kapanış tablosu](06_Validation/UAT_GELISTIRICI_YANITI.md).
- Hata kapanış oranı denetim envanterinde 15/15 = %100. Ürün hata yoğunluğu yalnız 13 belgelenmiş ürün kaydını sayar. İki CI kaydı paya katılmaz. Payda `1ec36f0` üzerindeki `src/apps` ve `src/config` üretim Python kaynaklarının boş ve yalnız yorum satırları hariç 1473 satırıdır. Test ve migration dosyaları hariçtir. Sonuç **8,83 hata/KLOC**. Bu oran tüm bulunmamış hataları veya bağımsız kabulü ifade etmez.

## Hata ve CI kayıtları

| Kimlik | Tür | GitHub kaydı | Durum |
|---|---|---|---|
| BUG-01 | ürün | [Geçmiş randevu bağlantısı formu açıyordu](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/issues/1) | Kapalı |
| BUG-02 | ürün | [Randevu konusu uzunluğu servis katmanında doğrulanmıyordu](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/issues/8) | Kapalı |
| BUG-03 | ürün | [Randevu servisi güncel öğrenci durumunu yeniden doğrulamıyordu](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/issues/9) | Kapalı |
| BUG-04 | ürün | [Oda kapatma onayı ve rezervasyon sayısı özeti eksikti](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/issues/10) | Kapalı |
| BUG-05 | ürün | [Yinelenen oda adı HTTP 500 hatası üretiyordu](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/issues/11) | Kapalı |
| BUG-06 | ürün | [Ofis saati ekleme ekranı yanlış başlık gösteriyordu](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/issues/12) | Kapalı |
| BUG-07 | ürün | [CSRF reddi yerelleştirilmemiş teknik sayfa gösteriyordu](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/issues/13) | Kapalı |
| BUG-08 | ürün | [Yerel doğrulama formu tarayıcıda reddediliyordu](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/issues/14) | Kapalı |
| R1 | ürün | [Bir yönetici rolünde ayrıcalıklı hesap koruması eksikti](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/issues/15) | Kapalı |
| R2 | ürün | [Akademisyen düzenlemesinde fakülte zorunluluğu korunmuyordu](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/issues/16) | Kapalı |
| R3 | ürün | [Önceki doğrulama akışı giriş kilidini korumuyordu](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/issues/17) | Kapalı |
| R4 | CI | [Kapsam eşiği önceki CI taslağında sonuç kapısına bağlı değildi](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/issues/18) | Kapalı |
| CR03-PAROLA | ürün | [Doğrulamada e-posta sahibinin yeni parola belirlemesi eksikti](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/issues/19) | Kapalı |
| CR03-WINDOWS | ürün | [Windows yerel posta izinleri doğrulanamıyordu](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/issues/20) | Kapalı |
| CI-F401 | CI | [Ruff kullanılmayan import nedeniyle PR doğrulamasını durdurdu](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/issues/21) | Kapalı |

Issue'lar daha önce dosya, test ve PR incelemelerinde doğrulanmış bulgular için geriye dönük olarak açıldı. Açılış tarihi gerçek GitHub işlem tarihidir. Ara koşularda ayrı SHA bulunmadığında Issue bunu açıkça belirtir. [Bağlantı ve retest envanteri](07_Defect_Management/Denetim_Issue_Kanitlari.json).

## Süreç ve erişim

- STP, ilk test tasarımları ve uygulama GitHub'a aynı ilk commit'te girdi. Yönergenin kod geliştirme öncesi GitHub kaydı adımı kanıtlanamıyor. Mevcut tarih değiştirilmedi. [İlk commit](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/commit/61ced3e257be59730860a3e1f221ae539ab5f9f8).
- Kimlik bilgisi kullanılmadan GitHub API'si depo erişilebilir ve public döndürdü. Ders sorumlusunun bağlantıyı açtığına ilişkin kanıt yok. Erişim için ayrıca davet gerekmiyor.
- Zeynep'in kişisel notu testleri okuduğunu ve ayrıca çalıştırmadığını belirtir. Dilara'nın onayı ve karşılıklı kapanışlar korunur. [Zeynep'in notu](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/pull/3#issuecomment-7651934640), [Dilara'nın onayı](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/pull/4#pullrequestreview-6306909030).

## Yönergenin teslim envanteri

| Dizin | Bulunan zorunlu dosyalar | Açık nokta |
|---|---|---|
| 01_Requirements | Project Vision, SRS, User Stories, Use Cases, Requirements Review | CR-03 beyanı kayıtlı. SRS v1.0 ve Requirements Review kapanışı bekleniyor. |
| 02_Test_Planning | STP, Risk Analysis, Test Cases, Traceability Matrix, Test_Data | Kod öncesi GitHub kaydı kanıtı |
| 03_Application | src, tests, bağımlılıklar ve demo yapılandırması | Canlı sunum |
| 04_Static_Verification | Code Review ve Static Analysis | Belgelenmiş |
| 05_Dynamic_Testing | Unit, Integration, System ve Coverage_Report | Belgelenmiş. NFR-04 hata adedi ölçülmedi. |
| 06_Validation | UAT_Report ve doğrulanmış anonim kanıt | Bağımsız 5 Pass ve Koşullu Kabul. Kapanış teyidi bekleniyor. |
| 07_Defect_Management | Bug_Report, Change Request, Regression Report | CR-03 tarihli beyanı kayıtlı. İmzalı belge sunulmadı. |
| 08_Final_Assessment | Quality Metrics, VV Summary, Individual Contributions, AI Usage Declaration | Final gönderimi ve canlı sunum |
| Kök ve iş akışları | README, .github/workflows, GitHub erişimi ve sürüm referansları | Ders kanalında teslim teyidi |

Yüksek kapsam, test edilen davranışın ölçümüdür. Hatasızlığı veya kullanıcı kabulünü tek başına kanıtlamaz. Kalan işlemler [teslim takibinde](FINAL_TESLIM_TAKIP.md) ve önceki dosyalar [denetim öncesi arşivde](08_Final_Assessment/Archive/pre-denetim-1ec36f0) yer alır.
