# Kaynak testlerin korunması

Bu `.py.txt` dosyaları `987ea969375b6756c5d0db76a120a15e1bd46766` commit'indeki ilgili test dosyalarının özgün kopyalarıdır. Test keşfine girmezler; canlı/uyarlanmış testler `src/apps` altındadır. Kaynak branch/commit de değiştirilmedi.

Altı profil testi ve onaylı randevu iptali testi alındı. Başlayan rezervasyonun kota dışında olması, doğrudan kayıt, tarih/saat aktarımı, mobil Hesabım ve öğrencinin yönetici oluşturamaması testleri korundu. Mevcut daha güçlü 403 engeli, ayrı takvim alanı kimliği ve kapsam dışı reset route'u yokluğu uyarlamalarda açıkça korunur.

İki e-posta ile şifre sıfırlama testi ve panelden süper kullanıcı oluşturma testi `accounts/test_upstream_scope.py` içinde gerekçeli Skip olarak saklanır. Kaynak dalda mevcut olan, e-posta doğrulama etkinleştirildiğinde farklı kayıt davranışı bekleyen koşullu test kolu çalışır uygulamaya taşınmadı; özgün metni burada ve Git'te durur. Kayıt posta hizmeti olmadan doğrudan çalışır. Oda kapatmanın önizleme kontrolleri mevcut yönetim testine eklenmiştir; Dilara'nın onay adımlarını kullanan yardımcısı korunur.

[Kararlar ve 26 dosya incelemesi](../../../../08_Final_Assessment/INTEGRATION_REVIEW.md), [gerçek test sonuçları](../../../../05_Dynamic_Testing/INTEGRATION_TEST_REPORT.md).
