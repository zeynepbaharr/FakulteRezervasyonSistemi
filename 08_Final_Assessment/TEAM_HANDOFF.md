# İnsan katılımı gerektiren teslim adımları

## Birbirinizin kodunu inceleyin

Zeynep ve Dilara kalan bir teknik işi ayrı dallarda kendi hesaplarından yapar. Her öğrenci diğerinin en az bir Pull Request değişikliğini inceler. PR bağlantısını, bulguyu, geliştirici yanıtını ve kapanışı Code_Review_Report ile Individual_Contributions raporlarına ekler.

## İşveren onayını kaydedin

Gereksinim incelemesindeki bulguları işveren ekibiyle görüşün. Kabul edilen değişiklikleri ve tarihli onayı kaydedin. Onaylı SRS v1.0 belgesini arşivleyin. Konu onayı ve kod öncesi plan kaydı konusunda mevcut gerçek kanıtı bildirin.

## Bağımsız kabul ve kullanılabilirliği tamamlayın

Ders sorumlusunun eşleştirdiği grubun UAT formundaki beş senaryoyu v1.0 üzerinde çalıştırmasını isteyin. Değerlendirici gerçek sonucu, kanıtı ve kararını kendi adına kaydeder. Beş ilk kullanıcıyla ayrı kullanılabilirlik çalışmasında rezervasyon, iptal ve randevu görevlerini yardımsız verin. Katılımcı kodu, her görevin süresi, hata sayısı ve geri bildirim kaydedilir.

## Teslim ve sunum

Ders sorumlusunun GitHub kullanıcı adı öğrenildiğinde özel depoya erişimini sağlayın. Teslimde depo adresi, v1.1 etiketi ve SHA bildirilir. Sunumda öğrenci rezervasyonu, akademisyen onayı, geçen CI ve BUG-01 yeniden testi gösterilir.

## 10 Aralık iyileştirme teslimi

`dilara/proje-iyilestirme` branch'inde `fdcc238`, `f93d0c0`, `f1cec70` kod ve test commitleri hazırdır. [Güncel değerlendirmeyi](IMPROVEMENT_ASSESSMENT.md), yeni XLSX sayfalarını ve `Usability_Test_Plan.pdf` formunu inceleyin. Kod ve belgeler AI desteklidir; commit yazarı bilgisi insan PR incelemesi sayılmaz. Push/merge ve uzak CI bu oturumda yapılmadı. Gereksinim belirsizlikleri işverenle, kullanılabilirlik beş gerçek katılımcıyla, UAT bağımsız grupla tamamlanmalıdır.

## Kontrollü entegrasyon — 10 Aralık 2026

Dört Dilara commiti korunarak `987ea96` kaynağından uygun geliştirmeler entegre edildi; çalışma `dilara/proje-iyilestirme` üzerindedir. Kaynak dalın tamamı merge edilmedi. [26 dosya/karar incelemesini](INTEGRATION_REVIEW.md), [güncel test raporunu](../05_Dynamic_Testing/INTEGRATION_TEST_REPORT.md) ve [RTM ekini](../02_Test_Planning/Integration_Traceability.json) kullanın. Önceki PDF/XLSX ve önceki bölümdeki test sayıları önceki revizyonun kayıtlarıdır.

Zeynep dalındaki [bağımsız kabul ve kullanılabilirlik kayıt formu](../06_Validation/DEGERLENDIRME_KAYDI.md) boş olarak korundu. İnsan yürütmesinde eski v1.0 yerine gerçekten test edilen entegrasyon commitini/sürümünü forma yazın. NFR-04/BG-02, işveren v1.0, karşılıklı PR incelemeleri ve insan katkı beyanları hâlâ bekler. Panelden tam yetkili yönetici açılması kapsam onayı olmadan etkinleştirilmedi. Kota/doluluk ayrımı Tablo 5/BR-06 yorumu olarak açıklandı. Push/merge onayı verilmedi; main değiştirilmedi.

## Aşama 3 devir kaydı

815e6a2 doğrulama/güvenlik, 4267033 ISUBÜ arayüz ve gerçek keşif/panel geliştirmeleridir. Güncel sonuçlar Stage3_Verification_Report.pdf, kökte UI_UX_IMPROVEMENT_REPORT.md ve EMAIL_VERIFICATION_REPORT.md içindedir. CR-03 onayının öğrenci tarafından bildirildiği ile gerçek işveren kanıtının beklediği ayrıdır. XLSX'lerin Aşama 3 CR03 sayfaları güncel; önceki PDF'ler tarihli kayıttır. Sentetik demo adresleri ve başlatma README'de, yerel parolalar yalnız özel geçici dosyada ve kullanıcıya verilen yanıttadır. Gerçek SMTP/insan kabulü için KALAN_INSAN_GOREVLERI.md izlenmeli; örnek posta gerçek teslim sayılmaz. Haftalık sürükle-bırak takvim, yeni yönetici yaratma veya bildirim kapsamı eklenmedi. İnsan inceleme/katkısı uydurulmadı.
