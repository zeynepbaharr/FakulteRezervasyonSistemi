# Nihai teslim denetimi

Nihai teslim adayı — 12.12.2026

İki işverenin 12.12.2026 ortak nihai kararı KABUL. SRS v1.0, RR-01–RR-05, CR-03 kapsamı ve KK-01–KK-09 yeniden değerlendirmesi onaylandı. Bu kayıt ortak beyana dayanır; imzalı belge değildir. Ayrı bireysel görüşler boş bırakıldı, geriye tarihli kayıt üretilmedi. Özgün ZIP ve 11 hash doğrulanan dosya özel arşivde değişmeden saklanır. GitHub kopyaları öğrenci numaraları/tam adlar çıkarılarak anonimleştirildi; kaynak ve kopya hashleri ayrıdır.

Önceki Koşullu Kabul tarihsel karardır. Bağımsız UAT 881e8f3 üzerinde 5 Pass, 0 Fail, 0 Blocked, 0 Not Run olarak korunur. Yeniden değerlendirmede yeni bağımsız test yapılmadı. UAT-05 destekli keşif, manuel önizleme sayısı ve yeniden açma eksikleri; UAT-02 zaman damgası ve UAT-03 talep öncesi görsel eksikleri kabulü engellemeyen takiplerdir. Yeni bağımsız SMTP/HTTPS, yük veya yeniden başlatma testi iddiası yoktur.

PR #22 ve #23 main dalına birleştirildi. Main referansı cac06977943f95adf7e92ff0e5ab1191b9459ebc. Merge sonrası CI #54 başarılı (test, Chromium, Firefox). v1.1-teslim.2 bu main commit’ini gösterir. Bu belge düzeltmeleri ayrı PR ile sunulur; mevcut etiketler değişmez. Yeni nihai etiket ancak düzeltme PR’sinin merge işleminden sonra oluşturulabilir. Uygulama ağacı 48d6b70de2189302948b318a79f87be2609d11b1 değişmedi. Onaylı SRS kimlikleri korunur. FR-18/AC-11.2/UC-06 yeni parola ve eski parola reddine; FR-15/UC-05 sayılı önizleme ve geri getirmeyen yeniden açmaya ayrıca eşlendi. AC-09.3 Pass ile bağımsız önizleme/yeniden açma yürütmesi aynı iddia değildir. RR-04 belge kapakları ve RR-05 geliştirici RTM eşitlemesi bu adayda tamamlandı; işverenin özgün geçmiş beyanı değiştirilmedi.

Gerekli teknik kontrol: kayıt/doğrulama ve oda yönetimi 27 hedefli SQLite regresyonu Pass (13,430 sn), SMTP yeniden gönderilmedi. Önceki tam ölçümler PostgreSQL 197 Pass/3 Skip, SQLite 184 Pass/16 Skip; 21 Unit/176 Integration; aynı 20 System senaryosu Chromium ve Firefox'ta 20'şer Pass. Bu sayılara 27 tekrar eklenmez. Satır 1133/1190=%95,21; dal 229/272=%84,19; ayrı AST deyim 1060/1111=%95,41. Kaynak kod değişmedi; main CI #54 başarılı: https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/actions/runs/48996964499. 26/26 güncel aday doğrulaması ve Windows 3 Pass/1 POSIX Skip önceki PR #22 kanıtı olarak korunur.

Gereksinim yürütme kapsamı özgün FR/NFR 23/23, CR-03 dahil 26/26. Geniş RTM 112/112 kanıt eşli; 110 teknik, 2 insan kaydı. Teste eşleme, yürütme ve Pass ayrı alanlardır; işveren Kabul kararı tek başına yeni test Pass üretmez. NFR-04 13e8b08 serisi 17,2/8,6/28,4 sn ortalamalar ve her görevde 5/5; görev hata adedi ölçülmedi. Eski seri ile birleştirilmedi. Ürün hata envanteri 13, CI kaydı 2; toplam 15/15 kapalı. Yoğunluk 13/1,473 = 8,83 hata/KLOC tarihli 1ec36f0 seçimine aittir.

Ekip içi tahmin 92/100; öğretim üyesi notu değildir. Belgelenen onaylar puana işlendi; geliştirme öncesi review/STP kronolojisi, boş bireysel görüşler, destekli UAT kapsamı ve henüz yapılmamış 17.12.2026 sunumu nedeniyle 100 verilmedi. Nihai kabul, teknik izlemelerin hepsinin yeniden test edildiği anlamına gelmez.

Mevcut v1.0=61ced3e257be59730860a3e1f221ae539ab5f9f8 ve v1.1=5927b26255672430cc3d2ff31dde4cd5c0c3e5b8 tarihsel referansları değiştirilmez. Nihai aday SHA bu belgelere ait commit ve ZIP manifestindedir. v1.1 tarihsel sürümdür; v1.1-teslim.2=cac06977943f95adf7e92ff0e5ab1191b9459ebc. Etiketler taşınmadı. Bu belge düzeltmeleri için yeni etiket ancak son merge sonrasında verilir. Repo kimlik bilgisi olmadan erişilebilir; hocanın bizzat açtığı doğrulanamaz.

Özgün UAT ZIP/PDF/ham görüntüler ile işveren ZIP'inin dış Isveren_Paket_Inceleme bağlantıları bu onay arşivinde yoktur. GitHub'da anonim özet ve hashler vardır; bu dış özgün dosyaların hepsinin tekrar görüldüğü iddia edilmez. DOCX özgünleri kişisel bilgiler nedeniyle yalnız özel arşivdedir. Bu adayda yeni özellik, arayüz, migration veya bağımsız onay üretilmedi.

## 15 kriter

1. **Vision ve SRS: 10/10.** İşveren onaylı bütünleşik SRS v1.0.
2. **US/AC/UC: 8/8.** Onaylı kimlikler ve RR-02/03 çapraz bağlantıları.
3. **Requirements Review: 4/5.** Ortak RR kararları var; geliştirme öncesi kayıt ve ayrı bireysel görüş yok.
4. **STP ve risk: 6/7.** Belgeler var; kod öncesi GitHub kronolojisi kanıtlanamaz.
5. **Test tasarımı: 8/10.** BVA/EP/karar/durum ve negatif kanıtlar; bazı manuel artefaktlar eksik.
6. **RTM: 5/5.** 99 onaylı kimlik geniş 112 kimlik içinde; eşleme/yürütme/Pass ayrı.
7. **Çalışan yazılım: 5/5.** Üç rol, DB, kurulum ve mevcut CI.
8. **Statik analiz/review: 10/10.** Üç ölçüt, karşılıklı review ve kapanışlar.
9. **Unit/Integration: 8/8.** 21 Unit +176 Integration Pass, 3 Skip.
10. **System/NFR: 6/7.** 20 System iki tarayıcı; gerçek SMTP ve NFR-04; hata adedi yok.
11. **Bağımsız UAT: 4/5.** 5 Pass ve nihai Kabul; UAT-05 destekli/manuel alt kapsam eksik.
12. **Defect/Regression: 5/5.** 15 kayıt kapalı; retest/regresyon ayrı.
13. **CI: 5/5.** Başarılı/başarısız gerçek kayıtlar, kapsam kapıları.
14. **Metrikler/sonuç: 5/5.** Gerçek paydalar, ayrı AST ve kabul/teknik ayrımı.
15. **Katkı/sunum: 3/5.** Gerçek Git katkısı/beyan; 17 Aralık sunumu henüz yapılmadı.

Kanıt: 06_Validation/Evidence/Isveren-Final-20261212/verified-approval.json. Önceki denetim ecf8036 arşivinde korunur.

## Son belge kalite kontrolü

İlk Git kaydı 61ced3e (10.12.2026 12:58:57 +03:00), çalışan uygulamayı, STP ve test tasarımlarını birlikte içerir. STP/Test Cases sonraki kayıtları 5927b26 (13:14:43) ve e1f79a5 (16:57:07) üzerindedir. Geliştirme öncesine ait bağımsız, tarihli STP/test tasarımı kanıtı bulunamadı. Belge iç tarihi veya PDF oluşturma metadatası, önceden hazırlanmış olduğunu kanıtlamaz. Süreç sapması: planlama önceliği doğrulanamıyor; geçmiş yeniden yazılmadı.

Özgün UAT_Final_Delivery.zip (kayıtlı SHA-256 4440dab90134c44e745a653d2a62dd7001de80dd3b1d49ead9523ff4e441e8c6) yerel erişilebilir arşivlerde bulunamadı; yeniden açılıp incelendiği iddia edilmez. ecf8036 içindeki verified-uat.json ve anonim yürütme CSV’si tekrar incelendi. UAT-02: iptal isteğinin ayrı zaman damgası yok. UAT-03: talep öncesi form görseli yok. UAT-05: destekli işlem keşfi; manuel önizleme sayısı ve yeniden açma gözlemi yok. Geliştirici oda yönetimi testleri 27 Pass kaydının alt kümesidir; bağımsız insan kanıtı yerine kullanılmaz.

NFR-04 güncel 13e8b08 serisi: görev ortalamaları 17,2 / 8,6 / 28,4 sn; her görevde 5/5, 180 sn sınırı içinde. Görev başına hata adedi mevcut kayıtlarda ölçülmedi; sıfır kabul edilmez. Eski görev süreleriyle birleştirilmez; ek katılımcı veya geri bildirim üretilmedi.

Tüm güncel teslim PDF/XLSX/JSON/Markdown dosyaları okunarak sınıflandırıldı. Kanıt ve arşiv dosyaları tarihsel tutulur; güncel karar onların üzerine yazılmaz. Ayrıntılı envanter: 05_Dynamic_Testing/Evidence/Final/document-quality-check.json. Puan tahmini 92/100 olarak korunur; yalnız metin eşitlemesi eksik insan kanıtlarını tamamlamaz.
