# Kalan insan görevleri — 12.12.2026

Teknik testler ve belgeler hazırdır; aşağıdakiler otomatik sonuçlarla doldurulamaz. Güncel ayrıntı FINAL_AUDIT_REPORT.md içindedir.

1. **Dilara / NFR-04:** K01–K05 süreleri alındı, her görevde 5/5 süre uygun. Test tarihi/sürümü, ilk kullanım, yardımsız başarı ve gerçek “Kullanırken zorlandığın bir yer oldu mu?” yanıtlarını teyit edip anonim kayda ekleyin. Yeniden ölçüm gerekiyorsa önceki bildirimi silmeyin.
2. **Bağımsız grup / UAT:** UAT_PAKETI.md ve UAT_Report.pdf içindeki beş senaryoyu geliştirici yönlendirmesi olmadan uygulayın; gerçek sonuç/kanıt/karar/onayı girin. Mevcut durum 5 Not Run.
3. **Eray ve Tuna / işveren:** ISVEREN_ONAY_FORMU.md üzerinden konu, SRS v1.0, Requirements Review ve CR-03 kapsam onaylarının gerçek mesaj/imza/tarihini sağlayın. Kullanıcının görüşme beyanı imzalı onay sayılmaz.
4. **Ekip / posta ve geçiş:** Yetkili mevcut SMTP/HTTPS ortamıyla gerçek teslimi doğrulayın; sırları depoya koymayın. Gerçek DB'ye geçişte yedek/plan ve eski öğrencilerin yeniden doğrulama iletişimi gerekir. Yerel migration testleri Pass.
5. **Tamamlanan GitHub işlemleri:** PR #5 bf34186 ile main’de; PR #2/#4 açıklamalarla kapalı, PR #3 zaten merge edilmiş. Karşılıklı inceleme ve kapanış tamam; tekrar görev değildir. Yeni belge güncellemeleri ayrı geliştirme dalından gelir, main’e doğrudan push/otomatik merge yapılmaz.
6. **Zeynep / erişim:** Repo özel; Serap hocanın davet ve kabul durumunu sahibi olarak doğrulayın. Mevcut oturum push yetkili, admin değil; hocanın hesabı bilinmiyor.
7. **Her öğrenci / sunum:** Kendi katkı ve kullanım beyanını kontrol edip kod/testleri açıklamaya hazırlanın. Yönergedeki sunum 17.12.2026. Nihai insan kabulünden sonra sürüm/etiket kararını verin; mevcut v1.0/v1.1 etiketleri taşınmaz.

Kendi dala commit/push son kullanıcı talebiyle yetkilidir; tekrar push onayı gerekmez. Bağımsız insan onayı, kişisel veri yayını veya main'e merge bunun kapsamına girmez.

## Son teknik kontrol

SMTP SSL/STARTTLS yapılandırması ve ayrı AST deyim ölçümü tamamlandı; gerçek inbox teslimi için kullanıcı hesabı/anahtarı ve alıcı kontrolü bekler. Talimat README’de. UAT paketi gönderildi beyanı alındı; gönderilen dosyanın tarih/manifest SHA’sı henüz bildirilmedi. Mevcut ZIP’in SHA’sını bilmeden geçmiş gönderimin sürümü yazılmaz. NFR-04 süreleri tekrar istenmiyor; yalnız ilk kullanım, yardımsız başarı, tarih/sürüm ve gerçek geri bildirim teyitleri eksik.
