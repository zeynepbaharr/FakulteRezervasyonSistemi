# Nihai teslim denetimi

## Güncel NFR-04 kanıtı — 12 Aralık 2026

Beş ilk kullanım oturumu için üç görev de 5/5 katılımcı tarafından yardım almadan ve 180 saniye içinde tamamlandı. K01 rezervasyon alanının ayırt edilmesiyle ilgili bir bulgu iletti. Hata sayısı ayrıca bildirilmedi. [Yürütme kaydı](06_Validation/DEGERLENDIRME_KAYDI.md#nfr-04-kullanılabilirlik-ölçümü) ve [sonuç özeti](06_Validation/NFR04_Kullanilabilirlik_Raporu.md) önceki teyitsiz süre bildirimlerinin yerini alır. Aşağıdaki puan tahminleri tarihsel değerlendirmelerdir.

Bağımsız UAT sonuçları, kabul kararı ve tarihli işveren onayları bekleniyor.

## Güncel gerçek SMTP teyidi

Gerçek Gmail SMTP sonucu - 12.12.2026

CR03-SMTP-REAL-01: Pass. 5e9286e sürümünde normal öğrenci kayıt formundan Gmail SMTP (587 STARTTLS) gönderimi yapıldı; uygulama gönderim hatası göstermedi. Kullanıcı iletinin Gmail kutusuna ulaştığını, bağlantıyla adresini doğruladığını ve öğrenci hesabıyla giriş yaptığını bu görüşmede teyit etti. Posta kutusu, doğrulama ve giriş sonucunun kaynağı kullanıcı teyididir; otomasyonun posta kutusunu okuduğu iddia edilmez. Tam tamamlanma saati ve teslim gecikmesi ölçülmedi. Adres, parola, token veya SECRET_KEY raporlanmaz. Kanıt: Evidence/Final/gmail-real-confirmed.json.

Geçerli/geçersiz/süresi dolmuş/tekrar token, kilit/pasiflik ve yeniden gönderme testleri korunur. Yeni gerçek kutu denemesi yalnız geçerli kayıt-link-giriş akışıdır; diğer negatif senaryolar mevcut otomatik testlerde Pass. Yerel gizli anahtar yalnız özel .env içinde yenilendi; Git/ZIP dışında kaldı. Bu raporlama güncellemesinde üretim kodu değişmedi.

Korunan sonuçlar: PostgreSQL 197 Pass / 3 Skip / 0 Fail; SQLite 184 Pass / 16 Skip / 0 Fail (200 keşif). 21 Unit, 176 Integration ve 20 farklı System senaryosu. Dört ayrı yerel ayar testi Pass. PR #7 CI #38/#39 bütün işleriyle success. Satır %95,21, dal %84,19; ayrı AST deyim 1060/1111 = %95,41. Yöntem ve sınırlar korunur. Gerçek SMTP senaryosu 200 otomatik testin içine tekrar eklenmez; bir ayrı gerçek teslim doğrulamasıdır.

Bağımsız UAT hâlâ 5 Not Run. Eray/Tuna sonuçları ve işveren SRS/Review/CR-03 onayları gelmedi. SMTP kullanıcı teyidi işveren kapsam onayı veya bağımsız UAT değildir. NFR-04 süreleri korunur; ilk kullanım, yardımsızlık, tarih/sürüm ve geri bildirim teyitleri eksiktir. Hoca erişimi kimliği ve bireysel sunum teyitleri açık kalır.

Tahmini değerlendirme 81/100: System ve fonksiyonel olmayan testler 5/7 yerine 6/7. Yalnız gerçek SMTP teslimi/doğrulama kanıtı için +1; NFR-04 eksikliği nedeniyle tam puan verilmez. Diğer 14 kriter değişmedi, aynı kanıt tekrar puanlanmadı. Nihai not öğretim üyesine aittir.

Aşağıdaki SMTP Not Run/teyit bekleniyor ifadeleri önceki tarihli durumdur.

## Devam kaydı - Gmail ve gönderilen UAT paketi

Son tamamlanan uygulama/test commiti 135556b, PR #7. #36 push ve #37 PR CI bütün işleriyle başarılı. Önceki PostgreSQL 197 Pass/3 Skip, SQLite 184 Pass/16 Skip, AST deyim %95,41, satır %95,21 ve dal %84,19 değerleri korunur; bu devamda aynı tam koşular tekrar yapılmadı.

Kullanıcı projeye özel Gmail, iki adımlı doğrulama ve uygulama parolası hazırladığını bildirdi. Kök `.env` 0600 izinli ve .gitignore tarafından dışlanmış olarak hazırlandı. Sabit Gmail 587 STARTTLS ayarı ve ayrı SQLite ile açık yerel başlatıcı hazır. Adres/parola/alıcı alanları kullanıcı tarafından yerelde doldurulacak; gizli değerler kaydedilmedi/yazdırılmadı. Dört yardımcı yapılandırma testi ve Django check Pass. **Gerçek SMTP mesaj gönderimi ve inbox teslimi henüz Not Run**; kullanıcı `.env hazır` diyene kadar bağımlı test başlatılmaz. Kullanıcı posta kutusu teyidi olmadan başarılı teslim iddiası yok.

Masaüstünde bulunan orijinal `FakulteRezervasyonSistemi-UAT.zip` manifest source_commit değeri **99fcd35135fca4b2cf7d5556f227618b34bd02b9**. SHA256 **5207eb4d92c16ad5240653d1966ad525c40056865a735735bc1d6cd2ee862e02**. Orijinal dosya değişmedi. Fiilî gönderim tarihi verilmedi; alıcı sonuçları bekleniyor. Önceki “manifest SHA bilinmiyor” ifadesi bulunan dosya için artık geçerli değil. SMTP aday ZIP’i farklı adla üretilir; eski gönderilen paket üzerine yazılmaz. Etkilenen CR-03 ve beş akışın yeni sürüme regresyon ihtiyacı önceki teknik bölümde belirtilmiştir.

Bağımsız UAT sonuçları ve işveren onayları henüz yok. NFR-04 gerçek koşul/geri bildirim teyidi, SMTP teslimi, hoca erişim kimliği ve sunum açık kalır. Yeni insan onayı veya katkı uydurulmaz; mevcut puan tahmini **80/100** değişmez.


## Son teknik ve akademik kapanış - 12.12.2026

Güncel main `8f745a4`: PR #6 birleştirilmiş, önceki PR #2/#4 kapanışları ve karşılıklı incelemeler tamam. Mevcut v1.0/v1.1 etiketleri korunur. Bu güncelleme yalnız mevcut e-posta doğrulamasının SMTP ayarlarını ve ölçüm/teslim belgelerini tamamlar; şifre sıfırlama/bildirim veya yeni UI yoktur.

PostgreSQL: **200 keşif / 197 Pass / 3 Skip / 0 Fail**. SQLite: **200 / 184 Pass / 16 Skip / 0 Fail**. Seviye: **21 Unit, 176 Integration** (PostgreSQL Pass), mevcut **20 farklı System** senaryosu. Yeni hedefli SMTP/doğrulama paketi 21 Pass. Geçerli/geçersiz/süresi dolmuş/tekrar token ve kilit/pasiflik testleri geçti. Ruff temiz; migration farkı yok. Retest: düz metin veya çakışan TLS üretimde reddedilir; SSL/STARTTLS transport mock testleri Pass. Tam koşu en az beş eski rol/profil/rezervasyon regresyonunu tekrar içerir. Eski testler ve kanıtlar silinmedi.

Kapsam: yürütülebilir satır **1133/1190 = %95,21**, dal **229/272 = %84,19**; satır oranı statement olarak yeniden adlandırılmadı. Ayrı AST deyim ölçümü **1060/1111 = %95,41** (SQLite). Python 3.14 üzerinde test sürecinde AST statement girişlerine bellek içi prob yerleştirildi; dosya kaynakları değiştirilmedi. Aynı satırdaki deyimler ayrı sayılır, docstringler korunur, çalışmayan deyimler kapsanmış görünmez. Yöntem bir proje ölçümüdür; ifade/bytecode dal kapsamı veya harici sertifikasyon değildir. Compound başlıklar ve deklarasyonlar dahildir; işaretlenemeyen derleyici düğümleri paydada korunur. İlk opcode tanısı nihai ölçüm değildir. Öztest ve ham çıktı Evidence/Final altında. CI'a ayrı %80 AST deyim kontrolü eklendi; mevcut satır/dal kapıları gevşetilmedi.

SMTP: mevcut Django backend’i, 587 STARTTLS veya 465 SSL. Üretimde tam bir şifreleme yöntemi zorunlu; her ikisi kapalı/açık reddedilir. Gerçek hesap/anahtar ve alıcı kutusu erişimi verilmedi. **Gerçek SMTP teslimi Not Run**, mock transport başarısı inbox teslimi değildir. Yeni mail metni farklı yeni parola adımını açıklar. Ortam değişkenleri ve sağlayıcı seçenekleri README’dedir. Testler locmem/mock kullanır, gerçek kişilere mail gitmez. Yeni hesap veya ücretli hizmet alınmadı.

NFR-04: K01–K05 bildirimlerinde rezervasyon 42/35/58/47/81, iptal 18/14/23/19/32, randevu 56/48/72/63/95 sn. Ortalamalar 52,6 / 21,2 / 66,8 sn; her görevde süre uygunluğu 5/5 (%100), eşik 4/5 ve <=180 sn. Eksikler: test tarihi, uygulama SHA, ilk kullanım, yardımsız başarılı tamamlama teyidi ve gerçek geri bildirimler. Kişisel isimler yok; kesin kabul henüz verilmez.

UAT paketi Eray/Tuna’ya gönderildi (kullanıcı beyanı); bağımsız sonuçlar henüz yok: **5 Not Run**. Gönderilen dosyanın tarih/manifest SHA’sı bildirilmedi; sürüm uydurulmadı. Yeni ZIP eski gönderilen paket yerine geçmişe dönük kullanılamaz. Bu sürümde CR-03 kayıt/doğrulama/yeniden gönderim/teslim hatası ve TLS senaryoları etkilenir. UAT-01–05 iş kuralları değişmedi; yeni sürüme kabul aktarımında bu beş akışın regresyonu ve CR-03 eki yeniden kontrol edilmelidir.

Önceki 15 kriter korunur. Yeni statement ölçümü teknik kapsam boşluğunu kapattı; aynı kod review/idari merge için puan eklenmedi. Tahmini **80/100**: kalite metrikleri kriteri 4’ten 5/5’e; diğerleri 8,7,2,6,8,4,5,10,8,5,0,4,5,3 olarak değişmedi. İşveren onayı, insan UAT ve sunum gerçekleşmiş gibi değerlendirilmedi. Gerçek SMTP/NFR-04 koşul teyidi eksikleri System puanında açık kalır. Nihai not öğretim üyesine aittir.

Aşağıdaki eski test sayıları, eksik statement ölçümü ve açık PR ifadeleri tarihsel kayıtlarıdır; güncel durum yukarıdadır.

## Güncel main ve kapanış kaydı - 12.12.2026

PR #5 kullanıcı tarafından `bf341864bf59a4876f5541cb4c8f90cf5f0cffa9` ile main’e birleştirildi (12.12.2026 01:51:25 Türkiye). Main [CI #32](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/actions/runs/48892799308) **success**. PR #2 ve #4 açıklama yorumlarıyla birleştirilmeden kapalı; PR #3 zaten birleştirilmişti. Karşılıklı review, kabul yorumları ve kaynak dallar korundu. Yeni merge veya yeniden inceleme gerekmiyor.

`03_Application` ağacı `00549448bb0f72c89696b6ca0f052e50084b43ed`; PR #5 ile main arasında uygulama ve CI farkı yok. R1/R2 korumaları, R3 kilit/pasiflik davranışı, R4 kapsam kapısı, Hesabım/profil/parola ve uygun arayüz geliştirmeleri main’de korunur. PR #4’ten alınan beş tarihli kanıtın SHA256 değerleri kaynakla eşleşir. Yeni özellik/test kodu eklenmedi; son başarılı CI yeniden doğrulandı, tamamlanan yerel tam koşu gereksiz yere tekrarlanmadı.

Bağımsız UAT **5 Not Run**; sonuç gelmedi. NFR-04 ilk kullanım/yardımsızlık/tarih/sürüm/geri bildirim teyidi, gerçek işveren onayları, gerçek SMTP teslimi ve hoca erişimi eksikleri değişmedi. Tahmini puan **79/100** olarak korunur; idari PR kapanışı için ikinci kez puan eklenmez. Mevcut v1.0/v1.1 etiketleri değiştirilmedi. Güncel GitHub kanıtı `05_Dynamic_Testing/Evidence/Final/main-merge-bf34186.json` içinde. Aşağıdaki önceki açık PR/merge bekleniyor ifadeleri bu kapanıştan önceki tarihli kayıttır.


12.12.2026 — **Teknik teslim adayı hazır; eksiksiz akademik kabul henüz tamamlanmadı.** Bu rapor Serap Ergün yönergesinin gerçek ölçümleri ve işveren v0.1/CR-03 kaydı üzerinden hazırlanmıştır. Tahmini puan öğretim üyesi notu değildir.

## Sürüm ve çalışma güvenliği

Çalışma dalı `dilara/proje-iyilestirme`. Test edilen HEAD: `c326d68d5108258ec09d97744393ddfc558eff0d`; uygulama ağacı `00549448bb0f72c89696b6ca0f052e50084b43ed`. Bu son hazırlık uygulama kaynaklarını değiştirmez. Mevcut yerel raporlar ve henüz pushlanmamış commitler korundu. İşveren DOCX ve hocanın PDF kaynakları değiştirilmedi. Önceki yerel PDF/XLSX içerikleri `08_Final_Assessment/Archive/pre-final-c326d68.zip` içinde saklandı; güncel PDF'lerin eski sayfaları açıkça tarihsel ek olarak işaretlidir. Eski XLSX hücre değer/formülleri korunarak `Final 12 Aralık` sayfaları eklendi.

Main ve Zeynep dalları değiştirilmedi. Main'e merge yapılmaz. Kullanıcının son talebi kendi dalına push ve yeni PR açmayı yetkilendirir. Git kimliği değişmez, başka kişi adına commit yoktur.

## Güncel GitHub ve kapanış kanıtı

- [PR #2](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/pull/2): açık, eski kaynak `987ea96` değişmemiştir. Eski CHANGES_REQUESTED kaydı korunur. Dilara’nın [12.12.2026 00:32:57 Türkiye tarihli kabul yorumu](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/pull/2#issuecomment-7635617290), PR #4 düzeltmelerini inceleyip kabul ettiğini doğrular. Dört bulgu güncel PR #5 sürümünde karşılanmıştır. Eski PR #2 kodunu yeniden birleştirmek gerekmez; kabul yorumu kaynak SHA’yı değiştirmez.
- [PR #3](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/pull/3): Zeynep'in ilk değişiklik talebi ve `cc48002` onayı gerçek kayıttır; `cc23887` ile daha önce birleştirilmiş. Parola sahipliği ve Windows posta koruması düzeltmesi Zeynep katkısıdır.
- [PR #4](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/pull/4): açık, `99b8d55`. Dilara'nın [gerçek APPROVED incelemesi](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/pull/4#pullrequestreview-6306909030) mevcut. Birleştirilmiş değildir. R1/R2 düzeltmeleri `a5a1f35`; kendi dalında `6278a59` ve ek regresyonlarla karşılığı var. Aynı düzeltmeler tekrar yazılmadı.
- R1 ayrıcalıklı hesap değişimi ve R2 akademisyen fakültesi kendi dalında retest Pass. R3 doğrulama sırasında kilit korunması ve R4 kapsam kapısı güncel altyapıda mevcut. Ayrıntı `ASAMA4_FINAL_DURUM_RAPORU.md` ve `CODE_REVIEW_PR2.md` içindedir.
- Entegrasyon doğrulaması: PR #4 ve PR #5 üretim kodu, şablon, migration, servis ve CI dosyaları aynıdır. Tek uygulama farkı kendi dalındaki 14 satırlık ek güvenlik testidir. PR #4’ün beş `Final-main-cc23887` ham kanıtı kayıpsız alındı; kendi güncel PDF’sinde Zeynep’in PR #4 raporu tarihsel ek olarak korunur. Git merge-tree denemesi beş çakışma gösterdi: `accounts/test_integration.py`, `Code_Review_Report.pdf`, `DEGERLENDIRME_KAYDI.md`, `AI_USAGE_LOG.md`, `KALAN_INSAN_GOREVLERI.md`. Deneme branch/index/çalışma dosyalarını değiştirmedi. PR #5 uygun kodu ve iki tarafın kanıtlarını içerdiği için önerilen yol yalnız PR #5 üzerinde son entegrasyon kararı, ardından karşılanan PR #2/#4’ü kapatmaktır. PR #4’ü ayrıca zorla birleştirmek veya Zeynep’ten aynı düzeltmeleri tekrar istemek gerekmez. Main’e merge yapılmadı.
- [Issue #1](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/issues/1) kapalı. R1/R2 ve CI-F401 ayrı PR/XLSX kayıtlarına bağlı; var olmayan Issue bağlantısı üretilmedi. Severity ve priority birbirinden ayrı. Eski XLSX hata kayıtları silinmedi.
- CI [#13](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/actions/runs/48636932210)/[#14](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/actions/runs/48637593299) Ruff F401 nedeniyle fail; test adımı koşmamıştır. `43ca87a` yalnız kullanılmayan importu kaldırdı. [#17](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/actions/runs/48739588041)/[#18](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/actions/runs/48739598100) ve [#24](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/actions/runs/48755859306)/[#25](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/actions/runs/48755870502) success. Ham son durum: `Evidence/Final/github-snapshot.json`, `github-reviews.json`.

## Gerçek final testleri

- PostgreSQL: 197 keşfedilmiş; **194 Pass / 0 Fail / 3 Skip**. Süre 108,389 saniye.
- SQLite: 197 keşfedilmiş; **181 Pass / 0 Fail / 16 Skip**. Süre 97,180 saniye. PostgreSQL'e özgü yarışlar ve kapsam dışı senaryolar başarı sayılmaz.
- Test seviyeleri: **18 Unit**, **176 Integration**, **20 farklı System**. System senaryoları Chrome ve Firefox'ta ayrı ayrı **20/20 Pass**. Toplam 40 motor yürütmesi 40 farklı senaryo değildir.
- Son tam koşu en az beş mevcut regresyonu tekrar çalıştırır. R1/R2 retestleri ve önce başarısız kanıtlar ayrı gösterilir: `Regression_Test_Report.pdf`, `Evidence/Asama4/`.
- Ruff E4/E7/E9/F Pass; migration dry-run temiz. Testler silinmedi, kapılar/eşikler düşürülmedi.
- Yürütülebilir satır: **1131/1188 = %95,20**; dal: **227/270 = %84,07**. `.coveragerc` dışlamaları kayıttadır. **Satır kapsamı statement coverage değildir**; ayrı deyim ölçümü yoktur. CI ayrı %80/%70 kapıları geçti. HTML ve JSON `Coverage_Report/final-html/`, `final.json`.
- NFR-01: izole PostgreSQL, 30 oda / 1000 başlangıç rezervasyonu / 20 kullanıcı; kullanıcılar hazır olduktan sonra **309,6 sn**, **10.711 istek / 0 hata / p95 200 ms**. Oda takvimi 91 ms; rezervasyon 240 ms. Yük ortamı üretim SLA'sı değildir.
- NFR-05: ayrı süreçlerde yazılan/okunan kayıt korunur; `persistence.json` Pass. Temiz/tarihsel migration ve transaction testleri tam pakette geçer.
- Güvenlik/rol/CSRF/oturum/hesap kilidi/tek kullanımlı token ve sınır kontrolleri aynı uygulama testleri içinde Pass. Gerçek SMTP ortamı sağlanmadı; gerçek posta teslimi yapılmadı. Dosya simülasyonu ve teslim hatası kontrolleri bunun yerine gerçek teslim sayılmaz.

## NFR-04 ve bağımsız UAT

Kullanıcının ilettiği ölçümler anonim K01–K05 olarak işlendi. Rezervasyon süreleri 42/35/58/47/81 sn; iptal 18/14/23/19/32 sn; randevu 56/48/72/63/95 sn. Ortalamalar 52,6 / 21,2 / 66,8 sn. Her görevde süre koşuluna uyan **5/5 (%100)**; eşik ≥4/5 ve ≤180 sn.

İlk kullanım, yardımsız başarı, test tarihi/sürümü ve gerçek geri bildirimler doğrulanmadı. 12.12.2026 yalnız veri kayıt tarihidir. Bu bilgiler uydurulmadığı için **NFR-04/BG-02 kesin kabul bekler**. İsimler veya özel katılımcı formu depoya/pakete alınmaz. Önceki 15 otomatik UI ölçümü ayrı kanıttır; insan başarısı sayılmaz. Ayrıntı `06_Validation/NFR04_Kullanilabilirlik_Raporu.md`, anonim kayıt aracı `NFR04_Kayit_Formu.html`.

Bağımsız UAT: **5 Not Run / 0 Pass / 0 Fail / 0 Blocked**. İşverenin AC-04.1, 05.1, 07.1, 08.1, 09.3 kriterlerinden beş Given–When–Then hazırlandı. Teknik karşılıkları gerçek tarayıcı testlerinde Pass; bağımsız insan kararı yerine kullanılamaz. `UAT_Report.pdf` gerçek sonuç/geri bildirim/kanıt/karar/onay alanları boş, `UAT_PAKETI.md` kurulum ve gönderim metni hazırdır.

## Gereksinimler ve kapsam

Özgün işveren belgesi **v0.1, 07.12.2026**. Onaylı SRS v1.0 kanıtı yok; yeni `SRS.pdf` onaylı v1.0 olarak tanıtılmaz. CR-03 yalnız e-posta doğrulamasıdır; kullanıcı görüşme onayı bildirmiştir, gerçek işveren imza/mesaj kanıtı bekler. Şifre sıfırlama, bildirim, mobil uygulama, üniversite entegrasyonu, tekrarlı rezervasyon ve panelden tam yetkili yönetici oluşturma eklenmez.

FR-01–17, NFR-01–06, BR-01–08, US-01–10, bütün AC, UC-01–05, BG ve E-01–07 ayrı RTM satırlarıyla kontrol edildi. CR-03 ekleri FR-18/19, NFR-07, BR-09 ve E-08 ailesidir. **112 kimliğin 110'unda tamamlanmış teknik kanıt (%98,21)**; özgün FR/NFR **22/23 (%95,65)**. İlişkilendirme kapsamı %100; tamamlanmış yürütme/kabul %100 değildir. Tam liste: `requirement-results.json` ve XLSX Final 12 Aralık sayfası.

Aktif kota Tablo 5/BR-06 uyarınca henüz başlamamış Aktif rezervasyonlardır; başlamış rezervasyon bitene kadar fiziksel odayı işgal eder. 60 dakika dahil iptal, 1–3 saat, 14 dilim, 7 günlük sınır, kapasite, mükerrer randevu ve 20 dakikalık ofis/randevu kuralları korunur.

## Kalite metrikleri ve belge kontrolü

Pass Rate PostgreSQL 194/(194+0) = %100; Skip hariç. Bağımsız UAT ve doğrulanmamış insan koşulları buna eklenmez. Defect Closure ve Density yalnız tek GitHub Issue alt kümesinde 1/1=%100 ve 1/1,560=0,641 hata/KLOC; bütün proje hata envanteri anlamına gelmez. Tam evrensel değer, eksik Issue eşleştirmeleri nedeniyle N/A.

Aynı Radon üretim seçimiyle v1.0→aday: LOC **863→1560**, ortalama CC **2,89→3,88**, ortalama MI **80,02→69,25**. Artan kapsam/karmaşıklık gizlenmedi; üç metriğin hepsi iyileşti denmez. v1.0 tarihsel PostgreSQL 45 Pass, SQLite 44 Pass/1 Skip; önceki coverage JSON'ları korunur.

Yönergedeki tüm ana PDF/XLSX yolları mevcut; yeni SRS.pdf eklendi. 23 PDF'nin güncel bölümleri render edildi, ilk sayfalar ve örnek uzun tablolar/UAT formu görsel incelendi. Türkçe karakter ve tablo sığması kontrol edildi. Dört XLSX'te eski değer/formül koruması ve yeni NFR04 ortalama/başarı formülleri doğrulandı; bir süre 181 yapıldığında oran %80'e iner, geri alındığında %100 olur. Bu deneme insan sonucu değildir. Tarihsel arşivler ayrı kalır. Çalışan kod, kurallar ve tasarım değiştirilmedi.

## 100 puan üzerinden gerekçeli tahmin

1. **Project Vision ve SRS: 8/10.** 01_Requirements/Project_Vision.pdf; SRS.pdf; özgün v0.1. İşveren onaylı v1.0 ve CR-03 kanıtı eksik.

2. **User Story, AC ve Use Case: 7/8.** User_Stories.pdf; Use_Case_Specs.pdf; tüm US/AC/UC RTM eşlemesi. İnsan kabulü bekler.

3. **Requirements Review: 2/5.** Requirements_Review.pdf; teknik yorumlar kayıtlı. Gerçek işveren review/onay tutanağı eksik.

4. **STP ve risk analizi: 6/7.** Software_Test_Plan.pdf; Risk_Analysis.xlsx. Teknik ortam ve riskler kayıtlı; insan çıkış koşulları açık.

5. **Test tasarım teknikleri ve Test Cases: 8/10.** Test_Cases.xlsx; sınır, EP, karar/durum, negatif ve yarış testleri. İnsan gözlem kayıtları eksik.

6. **RTM: 4/5.** Traceability_Matrix.xlsx; 112 kimlik eşlenmiş, 110 teknik kanıtlı. NFR-04/BG-02 kesin kabul bekler.

7. **Çalışan yazılım ve teknik yapı: 5/5.** 03_Application; kaynak/bağımlılık/migration/kurgu seed; iki DB ve iki tarayıcı başarılı.

8. **Statik analiz, kalite ve Code Review: 10/10.** Ruff Pass, aynı kapsamda üç Radon metriği, gerçek karşılıklı PR2/3 review, PR4 geliştirici yanıtı/düzeltme/onayı ve PR2 kabul yorumu mevcut. İnceleme düzeltme-kabul zinciri tamamlandı. Ölçülmeyen tekrar metriği N/A olarak korunur; yönergenin en az üç kalite ölçütü koşulu karşılanır. Eski PR’ın idari kapanışı yeni kod review görevi değildir.

9. **Unit ve Integration: 8/8.** 18 Unit; 176 Integration Pass. DB/HTTP kullanan booking_rules Unit sayılmadı.

10. **System ve fonksiyonel olmayan testler: 6/7.** 20 System iki tarayıcıda; NFR-01 Pass. Gmail gerçek teslimi, link doğrulaması ve öğrenci girişi kullanıcı teyidiyle Pass. NFR-04 koşul/geri bildirim teyidi bekler.

11. **Bağımsız UAT: 0/5.** UAT_Report.pdf; 5 Given–When–Then hazır, 5 Not Run. Otomatik karşılıklar insan kabulü sayılmaz.

12. **Defect Management ve Regression: 4/5.** Bug_Report.xlsx; Issue #1; CI-F401; R1/R2 retest; en az 5 regresyon Pass. Bazı eski bulguların ayrı Issue kaydı yok.

13. **Test otomasyonu ve CI: 5/5.** .github/workflows; gerçek başarısız #13/#14 ve başarılı #17/#18/#24/#25. Son push CI ayrıca izlenir.

14. **Kalite metrikleri ve sonuç raporu: 5/5.** Quality_Metrics_Report.pdf; VV_Summary_Report.pdf. Satır/deyim ayrımı açık, bağımsız kabul tamamlanmadı.

15. **Bireysel katkı ve sunum: 3/5.** Individual_Contributions.pdf; AI_Usage_Declaration.pdf; gerçek Git kayıtları. Her öğrencinin teyidi ve 17.12.2026 sunumu bekler.

**Toplam: 81/100 tahmini (önceki 80/100; tarihsel 79/100 ve 78/100).** Önceki 78→79 artışı kod incelemesi kapanışı, son 79→80 artışı ayrı AST deyim ölçümü ve kapsam kanıtı içindir. UAT, işveren onayı, sunum veya kullanılabilirlik koşulları için yeni kanıt oluşmadığından diğer puanlar değiştirilmedi. Eksik insan kanıtları tamamlanmadan 100/100 iddiası yoktur. Nihai not Serap hocaya aittir.

## Sürüm, paket ve insan işlemleri

Mevcut v1.0 `61ced3e257be59730860a3e1f221ae539ab5f9f8`; v1.1 `5927b26255672430cc3d2ff31dde4cd5c0c3e5b8`. Bunlar tarihsel sürümlerdir; etiketler taşınmadı. Güncel kabul adayı bu rapordaki uygulama ağacı ve final belge commitidir. Mevcut v1.1'i değiştirmek yerine, insan kabulü tamamlanınca yeni sürüm etiketi kararı verilmelidir.

Repo özeldir. Mevcut kimlik push/pull yetkili fakat admin değildir; hocanın hesabı/erişim kaydı bilinmediği için erişimi doğrulanamadı. Zeynep repo sahibi olarak hocanın davetini ve kabulünü kontrol etmeli. Son push/PR/CI adresi paket içindeki TESLIM_MANIFEST.json ve güncel takip kaydında verilir.

Dilara: gerçek NFR04 test tarihi/SHA/ilk kullanım/yardımsızlık/başarı ve geri bildirimleri teyit edip anonim kayda eklemek; işverene onay formunu ve bağımsız gruba UAT paketini göndermek; bireysel katkıyı incelemek. Zeynep: PR #5’in son belge/ek test farkı için entegrasyon kararı, ardından PR #2/#4 idari kapanışı, hoca erişimi ve kendi katkı teyidi. PR #3 ve PR #4 için tamamlanmış karşılıklı kod incelemeleri tekrar istenmez. İşveren Eray/Tuna: gerçek SRS/review/CR-03 onayı. Eşleştirilmiş bağımsız grup: beş UAT senaryosu ve gerçek kabul kararı. Ekip: SMTP/HTTPS gerçek teslim doğrulaması ve 17.12.2026 sunumu.

Paketler: `/Users/dilarabebek/Desktop/FakulteRezervasyonSistemi-Final.zip` ve `/Users/dilarabebek/Desktop/FakulteRezervasyonSistemi-UAT.zip`. Parola/token/yerel DB/bağımlılık/önbellek/özel katılımcı kaydı yoktur. Paket final SHA/uygulama ağacı ve SHA256 dosya listesini içerir. **Teknik aday gönderilebilir; eksiksiz nihai akademik kabul henüz yoktur.**

## Final GitHub ve paket yürütme kaydı

`54449425f0b54d03555d3a267ce53d73b12ec1ce` kendi dalına push edildi. [Final PR #5](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/pull/5) açıldı; merge yapılmadı. [Push #26](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/actions/runs/48882134792) ve [PR #27](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/actions/runs/48882238057) **success**; her ikisinde PostgreSQL/statik iş ve iki tarayıcı işi başarılı. Bu sonuçlar `ci-5444942.json` içinde gerçek metadata ile korunur. Takip eden teslim kaydı commiti aynı uygulama ağacını kullanır; son SHA ve o SHA'nın CI durumu ZIP içindeki manifestte yer alır.

UAT ZIP ayrı geçici dizine açıldı: migrate, seed_demo iki kez, Django check ve üç rolün gerçek giriş formundan oturum açması **Pass**. İlk yardımcı paket betiğinde açık type=submit seçicisi bulunamadı; mevcut sistem testinin Giriş yap rol seçicisiyle düzeltilip yeniden doğrulandı. Ürün kodunda değişiklik yok. Destek betiği hatası kanıt notunda korunur. Yerel sunum `http://127.0.0.1:8001/giris/`; rastgele demo parolası yalnız yerel 0600 izinli özel dosyada, Git/ZIP dışında tutulur.

ZIP CRC ve her dosyanın manifest SHA256 kontrolü geçti. Tarihsel görev dağılımındaki öğrenci numaraları yalnız teslim kopyasında çıkarıldı; özgün kayıt depoda korunur. Gerçek katılımcı isimleri, canlı parola/token ve yerel veritabanları pakette yoktur. CI ve son belge commitinin ardından paketler aynı yollarda yeniden üretilecektir.

## Karşılıklı inceleme kapanışı - 12.12.2026 güncel kayıt

PR #2/#3/#4/#5 metadata, review, satır yorumu, tartışma, geliştirici açıklaması, düzeltme commitleri ve CI kayıtları yeniden okundu. **Dilara -> Zeynep ve Zeynep -> Dilara karşılıklı kod incelemeleri tamamdır.** PR #5 üzerinde henüz yeni review yoktur; bu, önceki tamamlanmış incelemeleri eksik hale getirmez. Final farkı belge/kanıt güncellemesi ve daha önce doğrulanmış ek güvenlik testidir.

PR #2’deki R1/R2/R3/R4 ortak güncel sürümde karşılanır; kaynak dalın değişmemesi geçmişin korunduğunu gösterir. Uygun Hesabım/profil/parola ve arayüz geliştirmeleri c961602/PR #3 yoluyla korunmuştur. Kapsam dışı şifre sıfırlama ve panelden tam yetkili yönetici oluşturma geri alınmaz. PR #4 onayı ile PR #2 kabul yorumu gerçek kapanış kanıtıdır; yeni bir Zeynep geliştirme görevi yoktur.

Ham güncel kanıt `05_Dynamic_Testing/Evidence/Final/review-closure-20261212.json`; karşılaştırma ve sanal merge çıktısı da aynı dosyadadır. PR #4’ten taşınan beş dosyanın SHA256’sı kaynak git bloblarıyla eşleşir. Önceki review geçmişi ve özgün test logları silinmedi. Sadece belge/kanıt değişti; 03_Application ağacı `00549448bb0f72c89696b6ca0f052e50084b43ed` olarak korunur. Bu güncelleme bağımsız UAT veya işveren onayı üretmez.
