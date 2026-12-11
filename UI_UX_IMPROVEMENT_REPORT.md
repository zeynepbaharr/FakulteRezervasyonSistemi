# Aşama 3 — UI/UX iyileştirmesi

Başlangıç 7744b76; önceki çalışan Django Templates/Admin mimarisi ve servis kısıtları korunmuştur. Önceki ekran kanıtları Evidence/Integration/Screens-Reviewed altında aynı kaynak revizyonuna aittir. Yeni önce/sonra koşuları Evidence/Stage3/Screens, Screens-Final, Screens-Compact ve Screens-Release altında tarihli kayıt olarak korunur; eski görüntüler yeniden üretilmiş gibi sunulmaz.

## Gerçek bulgular ve değişiklikler

Genel ürün adı ISUBÜ Kampüs Rezervasyon Sistemi oldu. Akademik belgelerde resmî proje adı korunur. Üniversitenin kurumsal sayfası mavi rengi tarif eder; yayımladığı kurumsal JPG'nin baskın renkleri RGB (38,85,165) ve (98,195,178) olarak örneklendi. Kanıt official-colors.json içindedir. Bunlar resmî HEX standardı diye sunulmaz; koyu metin/zeminler erişilebilirlik uyarlamalarıdır. Logo kullanım şartları doğrulanamadığı için resmî logo kullanılmadı. Tipografik kimlik ve projeye ait K favicon'u kullanılır. Altlık prototip olduğunu belirtir. Önceki kütüphane görseli AI görselidir; gerçek üniversite mekânı olduğu iddia edilmez.

Kaynaklar: https://www.isparta.edu.tr/kurumsal/ ; https://www.isparta.edu.tr/kurumsal/img/logo/isubu-logo-kurumsal-01.jpg ; https://birim1.isparta.edu.tr/tr/haber/ogrenci-e-posta-adresleri-hakkinda-7224h.html . Öğrenci uzantısı @isparta.edu.tr olarak doğrulandı; mevcut varsayılan zaten aynı olduğundan üretim varsayılanı değiştirilmedi. Öğrenci numarası biçimi zorunlu yeni kural yapılmadı. Uzantı denetimi personel/öğrenci statüsünün kesin kanıtı değildir.

Başlangıçta kullanıcı bütün odaları tek tek açıyordu; oda adı, kapasite, tarih/saat/süre, tür ve yalnız müsait filtreleri eklendi. Gerçek slot kayıtları üzerinden doluluk hesaplanır. Doluluk hatasında aynı fakülte/kapasite ve aralığa uygun alternatifler gelir; otomatik rezervasyon yapılmaz. 32 oda için sorgu sayısı sınırı testi eklenerek oda başına sorgu artışı engellendi.

Öğrenci sayfası kişisel karşılama, gerçek gelecek kota hakkı, yaklaşan rezervasyon/randevu ve hızlı bağlantılar sunar. Başlamış kayıt kotadan çıkar, fiziksel doluluk korunur. Takvim 14 dilim, seçilen 1–3 saat işaretlemesi ve geçersiz aralığa ön kontrol içerir; sunucu doğrulamaları değişmez. Rezervasyon özeti fakülte/oda/tarih/saat/süre/tür/kişi sayısını gösterir. İptal onayı işlem bilgilerini içerir. Geçmiş/durum filtreleri ve 60 dakika açıklaması vardır.

Akademisyen araması ad/soyad ve fakülteyle çalışır; en yakın müsait slot gerçek blok/randevulardan hesaplanır, yalnız müsait seçimi vardır. Uydurma unvan/fotoğraf/ofis eklenmedi. 20 dakika/10–200 karakter ve sayaç korundu. Akademisyen paneline bugünkü/yaklaşan onaylı görüşme listeleri eklendi; tarihli ofis saati listesi ve bekleyen/geçmiş ayrımı sürer. Ofis formunda oluşacak 20 dakikalık slot sayısı ve düzenleme/silmenin randevuya etkisi açıklanır.

Yönetim aynı Django Admin üzerinde kalır. Fakülte/oda, açık/kapalı, günlük rezervasyon, öğrenci/akademisyen, aktif/pasif ve doğrulama durum sayıları gerçek sorgulardır. Günlük rezervasyon sayacı başlangıç tarihi bugün olan tüm durumları saydığını açıklar; gerçek kullanım oranı ölçülmediğinden uydurma doluluk yüzdesi yoktur. Panelden süper yönetici açma ve e-posta doğrulama atlatma eklenmedi. Mevcut sayılı kapatma onayı, filtreler/sayfalama korundu.

Giriş/Hesabım şifre göster/gizle, Caps Lock uyarısı ve dinamik şifre kuralı yardımı aldı. Masaüstünde yan navigasyon; mobilde mevcut erişilebilir menü korunur. Büyük oda arama formunun ilk sürümde gereksiz dikey yer kapladığı ekran görüntüsünde görüldü; masaüstünde üç, tablette iki, mobilde bir sütuna alındı. Checkbox boyutu ve mobil özet satır birleşmesi düzeltildi. Yenileme/geri dönüşte form busy işareti temizlenir. Hata, boş ve yükleniyor durumları gerçek veriye dayanır.

## Erişilebilirlik ve doğrulama

1366×768, 1920×1080, 768×768 ve 390×768 otomatik taramalar yapıldı; 1920×1080 ayrıca yerel demo incelemesinde kullanıldı. Etiket/benzersiz kimlik/taşma ve klavye odak kontrolleri tarayıcı testindedir. Renk yanında durum metinleri, seçildi etiketi ve odak konturu vardır. Tam WCAG 2.2 AA sertifikası iddia edilmez; otomasyon gerçek beş katılımcılı kullanılabilirlik ölçümünün yerine geçmez. İlk filtre eklenince durum option'ları eski global metin seçicilerini belirsiz yaptı; assertion aynı kayıt kartına daraltıldı, iş kuralı gevşetilmedi.

Son sayılar Stage3_Verification_Report.pdf ve Evidence/Stage3/*.json üzerinden okunmalıdır. Kaynak ve değişen dosyalar source-manifest.json ile belirlenir. Uzak CI çalıştırılmadı. İnsan görevleri KALAN_INSAN_GOREVLERI.md içindedir. Gerçek SMTP yoktur; yerel posta simülasyondur. Kullanıcı tarafından istenen görsel ve işlevsel geliştirmeler özgün işveren SRS'sine yeni onaylı zorunluluk gibi yazılmaz; e-posta değişikliği CR-03'te ayrı kaydedilir.

Eş zamanlı kapatma/çakışma sonrasında oda ve takvim yeniden okunur; stale açık form gösterilmez. Deterministik kapanış regresyonu DiscoveryTests içinde geçti. Doğrulama sonrası eski öğrenci oturumu geçersizleşir ve giriş kilidi korunur.

Dört ana metin renk çifti için kontrast ölçümü: 7,18 / 15,32 / 6,18 / 8,99. W3C WCAG 2.2 SC 1.4.3 açıklamasındaki normal metin 4,5:1 eşiğiyle karşılaştırıldı (https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html). Bu sınırlı ölçüm tüm sayfalar veya tam AA uyumluluğu iddiası değildir; contrast.json ham kayıttır.

Son test ve kapsam sayıları: PostgreSQL 180 Pass/3 Skip, SQLite 167 Pass/16 Skip, Chrome/Firefox 18’er Pass; 1025/1081 satır ve 203/244 dal. Son yük oluşturma p95 350 ms. Yönetimde yeni doğrulama tarihi alanının etiketi de Türkçeleştirildi ve yerel tarayıcıda doğrulandı. Ayrı ek kapsam komutu bir kez DEBUG/SECRET_KEY ortamı verilmediği için hazırlıkta hata verdi; doğru ortamla tekrar geçti. Başarısız çıktı korunur.
