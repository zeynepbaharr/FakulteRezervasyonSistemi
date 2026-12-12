> Güncel teslim notu: 12.12.2026 güncel durum: işverenlerin ortak nihai kararı Kabul. SRS v1.0, RR-01–RR-05 ve CR-03 onaylıdır. Bağımsız UAT 5 Pass / 0 Fail / 0 Blocked / 0 Not Run; yeniden değerlendirmede yeni bağımsız test yapılmadı. Gerçek Gmail teslimi, doğrulama ve öğrenci girişi teyit edildi; tekrar gönderim yapılmadı. PR #22 ve #23 main dalına birleştirildi. Main referansı cac06977943f95adf7e92ff0e5ab1191b9459ebc. Merge sonrası CI #54 başarılı (test, Chromium, Firefox). v1.1-teslim.2 bu main commit’ini gösterir. Bu belge düzeltmeleri ayrı PR ile sunulur; mevcut etiketler değişmez. Yeni nihai etiket ancak düzeltme PR’sinin merge işleminden sonra oluşturulabilir.
> Aşağıdaki önceki aşama ve inceleme kayıtları tarihseldir; eski bekleyen işlemler güncel yapılacaklar listesi değildir.

# Aşama 4 — Karşılıklı kod incelemesi ve final teslim durumu

**Tarihsel denetim: 11.12.2026. Güncel final durum: FINAL_AUDIT_REPORT.md (12.12.2026).** Sonuç: Teknik ürünün çalışan ve CI'dan geçmiş bir sürümü main'de var; ancak final akademik kabul henüz tamamlanmış sayılmaz. Kendi dalımızdaki iki doğrulanmış güvenlik/veri bütünlüğü açığı bu oturumda yerel olarak giderildi. İnsan incelemeleri artık gerçek GitHub kayıtlarıyla mevcut; bağımsız UAT, beş katılımcılı kullanılabilirlik ve belgelenmiş işveren onayları bekliyor.

## 1. İncelenen sürümler ve çalışma güvenliği

Başlangıçta `dilara/proje-iyilestirme` dalında yalnız **untracked `CODE_REVIEW_PR2.md`** vardı. Dosya değiştirilmedi veya commit'e alınmadı; SHA-256 değeri `e606bd02b3c0fed564181ca37f32b329dedeab989b0fb61e10800c17a0c87fd0` korunur. Uzak dallar `git fetch origin` ile güncellendi. Yerel dal `43ca87a` iken kendi uzak dalı bir commit ilerideydi; tracked dosyaların temizliği ve ancestry doğrulanıp `backup/asama4-oncesi-20261211` alındı. Dal yalnız ileri taşınarak `cc48002`ye getirildi; merge veya geçmiş commitleri yeniden yazma yapılmadı.

Denetlenen referanslar:

- PR #2 kaynak dalı: `origin/gelistirme/arayuz-ve-hesap-guncellemeleri` — **987ea96**. Önceki incelemeden beri ilerlememiştir.
- PR #3 kaynak dalı: `origin/dilara/proje-iyilestirme` — **cc48002**.
- Güncel uzak main: **cc23887**, PR #3'ün merge commit'i. Bu merge daha önce GitHub'da yapılmış; bu oturumda main'e müdahale edilmedi. Yerel main referansı da değiştirilmedi.
- Zeynep'in sonraki çalışması: `origin/teslim/son-inceleme-duzeltmeleri` — **99b8d55**; düzeltme commit'i **a5a1f35**, inceleme PDF güncellemesi **2e29471**, main test kanıtı arşivi **99b8d55**. Bu dal [PR #4](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/pull/4) üzerinden açıktır.

Dolayısıyla “Zeynep düzeltmiş” ile “PR #2 güncellenmiş” aynı şey değildir: düzeltmeler PR #4 dalında, PR #2'nin kaynak dalında değil. Eski inceleme raporu tarihli kanıt olarak korunur; güncel karar bu rapordan okunmalıdır.

GitHub bağlantı aracı 404 verdiğinden mevcut Git erişimiyle salt okunur GitHub API kullanıldı. PR metadatası, incelemeler, satır yorumları, tartışma yorumları ve ilgili CI koşuları okundu. GitHub'a yorum, review, Issue, push veya merge gönderilmedi.

## 2. Gerçek PR incelemeleri, cevaplar ve CI

### PR #2 — açık, değişiklik talebi sürüyor

[PR #2](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/pull/2) hâlâ **open / merged=false**. Dilara'nın [CHANGES_REQUESTED incelemesi](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/pull/2#pullrequestreview-6288712346), 11.12.2026 01:08:20 Türkiye saatinde, `987ea96` üzerinde verilmiş. Altı satır yorumu var: CI'a hesap testlerinin eklenmesi; yeni yönetici yetkisi; süper kullanıcı kontrolü; akademisyen fakültesi; e-posta doğrulamasında kilidin korunması. Bunların bazıları olumlu doğrulama/aynı konunun devamıdır; altı bağımsız hata olarak sayılmaz.

PR #2'de Zeynep'in doğrudan satır yanıtı veya ayrı tartışma cevabı bulunmadı. Kod çözümü ve açıklama **PR #4 gövdesinde** bulunuyor; bu gövde gerçek bir geliştirici açıklamasıdır, PR #2'de olmayan yanıt varmış gibi sunulmaz.

Kaynak SHA için [#11 PR](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/actions/runs/48563080600) ve [#10 push](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/actions/runs/48563023514) başarılıdır. Bunlar eski kodun testleridir; dört bulgunun düzeltildiğini kanıtlamaz.

### PR #3 — incelenmiş, onaylanmış ve birleştirilmiş

[PR #3](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/pull/3), **closed / merged=true**. Merge: **11.12.2026 10:52:31 Türkiye**, `cc23887`.

Zeynep'in [ilk değişiklik talebi](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/pull/3#pullrequestreview-6294809218), 11.12.2026 10:36:56 Türkiye, `43ca87a` için:

1. Kayıt formunu dolduran kişiyle posta sahibi farklıysa, posta sahibi hesabı doğrularken parolayı da belirlemeli. Önceden kaydedilmiş parola yalnız link onayıyla geçerli kalmamalı.
2. Windows'taki yerel posta koruması POSIX `0600` bitlerine göre değerlendirilmemeli; platforma uygun erişim denetimi ve test bulunmalı.
3. `0007` migration'ı eski öğrencilerin doğrulamasını sıfırladığı için gerçek geçişte yedek, posta teslimi, doğru `PUBLIC_APP_URL` ve yeniden doğrulama planı gerekli.

**Karşılık:** `cc48002`nin Git yazarı Zeynep'tir. `verification.consume(token, password)`, yeni parola/tekrar formu, ilk kayıt parolasından farklı parola şartı ve parola hash'inin doğrulamayla birlikte atomik kaydı eklenmiş. Posta sahibi artık saldırganın önceden seçtiği parolayı etkinleştirmez. Başlangıç parolasının geçersizleşmesi için regresyon var. `mailbox.protect_directory` Windows'ta PowerShell ile geçerli kullanıcı SID'sine özel ACL, POSIX'te 0700/0600 kullanıyor; hata olursa koruma sessizce atlanmıyor. Bu katkıyı Dilara'nın yazdığı bir düzeltme olarak sahiplenmiyorum.

Zeynep'in [APPROVED incelemesi](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/pull/3#pullrequestreview-6294971303), 11.12.2026 10:52:28 Türkiye, `cc48002` üzerinde. Metinde parola adımı, Windows/POSIX koruması, veritabanı kopyasında geçiş ve CI doğrulanmış deniyor; gerçek SMTP ve bağımsız kabulün ayrıca gerektiği açıkça belirtiliyor. Bu oturumda gerçek Windows veya SMTP yürütmedim; bu kısımlarda onay metnini bağımsız yerel ölçümüm gibi sunmuyorum.

Aynı SHA'da [#18 PR](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/actions/runs/48739598100) ve [#17 push](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/actions/runs/48739588041) başarılı. Önceki F401 hatası ve #13/#14 başarısızlık kayıtları `07_Defect_Management/CI_F401_FIX.md` içinde korunur.

### PR #4 — Zeynep'in son düzeltmeleri burada

PR açıklamasında akademisyen düzenleme kontrolü, devredilmiş yöneticinin ayrıcalıklı hesaplara erişememesi, kilit koruması ve final belge kontrol listesi belirtiliyor. Açıklamadaki **29 hedefli test** yazarın beyanıdır; bizim bu oturumdaki test sayımız aşağıda ayrıca verilir. Bu PR'de ayrıca gönderilmiş review/satır yorumuna rastlanmadı.

`99b8d55` için [#25 PR](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/actions/runs/48755870502) ve [#24 push](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/actions/runs/48755859306) **success**. Açık PR #4 henüz main'e alınmamış; onayı veya merge'i bizim tarafımızdan yapılmadı.

## 3. Dört temel bulgunun tek tek sonucu

### R1 — normal yönetici mevcut süper kullanıcının parolasını değiştirebiliyor

- **PR #2 / 987ea96:** düzeltilmemiş. `accounts/admin.py` hâlâ yalnız yeni yönetici oluştururken `not change` kontrolü yapıyor. Önceki yeniden üretim aynı SHA için geçerli.
- **PR #4 / a5a1f35:** düzeltme var. `AccountAdmin.get_queryset` süper kullanıcı olmayan yöneticiden `role=admin` veya `is_staff/is_superuser` hesapları saklıyor; Django'nun nesne/düzenleme/parola yolları da bu sorguyu kullanıyor.
- **Kendi güncel dalımız cc48002:** eksik devam ediyordu. Yeni regresyon öncesi ayrıcalıklı hesap listede görüldü; test başarısız oldu.
- **Bu oturum:** Zeynep'in aynı dar düzeltmesi kendi dalımıza uyarlandı. Mevcut yöneticinin öğrenci/akademisyen yönetimi korundu. Ek regresyonla doğrudan parola URL'sine GET/POST **404**, eski parola geçerli ve toplu pasifleştirme sonrası hedef etkin kaldı. Bu kontrol anonim veya normal öğrencinin yöneticiye dönüştüğü iddiası değildir; ön koşul `change_user` izni olan devredilmiş yöneticidir.

### R2 — akademisyenin fakültesi düzenlerken boşaltılabiliyor

- **PR #2:** oluşturmadaki fakülte şartı doğru; düzenleme açığı düzeltilmemiş.
- **PR #4:** `AccountChangeForm.clean()` ve `AccountAdmin.form` ile role bağlı düzenleme kontrolü var.
- **Kendi güncel dalımız cc48002:** hâlâ açıktı; yeni testte fakültenin boşaltılması reddedilmedi.
- **Bu oturum:** Zeynep'in düzenleme formu doğrulaması uyarlandı. Boş fakülte Türkçe alan hatasıyla reddediliyor, önceki fakülte korunuyor. Öğrenci/yönetici fakültesi zorunlu hale getirilmedi; şema değiştirilmedi.

### R3 — opsiyonel doğrulama giriş kilidini sıfırlıyor

- **PR #2:** eski `StudentProfileForm.register` içindeki `locked_until=None`, `failed_attempts=0` atamaları devam ediyor. Yalnız `EMAIL_ACCOUNT_FLOWS=1` ve mevcut doğrulanmamış hesap yolunda oluştuğu sınırı korunur; varsayılan kapalı özellik açıkmış gibi değerlendirilmez.
- **Kendi dalımız cc48002 ve PR #4:** bu eski kod kullanılmıyor. Yeni `verification.consume` parola/kanıt alanlarını günceller, kilit/sayaç/pasiflik alanlarını sıfırlamaz. Önceden eklenmiş kilit/pasiflik ve eski oturum regresyonları mevcut.
- **Bu oturum:** aynı işi tekrar geliştirmedim; mevcut doğrulama testleri yeni parola akışıyla birlikte geçti. Gerçek SMTP testi yapılmış sayılmadı.

### R4 — CI kapsam raporu üretiyor, eşik düşüşünü reddetmiyor

- **PR #2:** `coverage json/html` var, ayrı eşik komutu hâlâ yok.
- **Kendi dalımız ve PR #4:** `check_coverage.py` workflow'da mevcut; yürütülebilir satır %80 ve dal %70 ayrı kapılar. `apps.accounts` da test ediliyor. Önceki manuel CI yorumunun olumlu yönü hâlâ doğru.
- **Bu oturum:** kapı yerelde tekrar geçti: **1129/1188 yürütülebilir satır (%95,03), 225/270 dal (%83,33)**. Bu değerleri statement/deyim kapsamı diye yeniden adlandırmadım. Araç sınırlılığı final raporda korunmalı.

**Özet:** Dört bulgunun PR #2 kaynak dalında kapanması henüz gerçekleşmedi. R1/R2 PR #4'te; R3/R4 ortak main/PR #3 altyapısında çözülmüş. Kendi dalımızda yalnız kalan R1/R2 düzeltildi. R1/R2'nin eski main'den devralındığına ilişkin önceki rapor notu geçerlidir; bunlar Zeynep'in yeni getirdiği anonim açıklar diye sunulmaz.

## 4. Yerel düzeltme, gerçek test ve kanıt

Değişen uygulama/test dosyaları:

- `03_Application/src/apps/accounts/admin.py`: Zeynep'in `a5a1f35` düzeltmesinden alınan `AccountChangeForm` ve ayrıcalıklı hesap sorgu kısıtı. Bu dosyanın güncel içeriği PR #4'teki karşılığıyla aynıdır.
- `03_Application/src/apps/accounts/test_integration.py`: Zeynep'in iki regresyonu korundu; ayrıca parola değiştirme ve toplu pasifleştirme yolunu sınayan bir regresyon eklendi. İş servisi, migration, e-posta kuralı veya UI tasarımı değiştirilmedi.

[Gerçek çıktılar](05_Dynamic_Testing/Evidence/Asama4/):

- `before-admin.txt`: düzeltmeden önce iki hedefli regresyon **2 Fail**. Uzun sentetik HTML gövdeleri çıkarıldı; assertion, traceback ve sonuçlar korunur.
- `after-admin.txt`: iki düzeltme uygulandıktan sonra hesap entegrasyon grubu **11/11 Pass**.
- `security.txt`: yeni parola/aksiyon regresyonu dahil hesap entegrasyonu ve e-posta doğrulama **30/30 Pass**. Bu sayı önceki koşuyla toplanmaz.
- `sqlite-regression.txt`: **197 test; 181 Pass, 0 Fail, 16 Skip**. Skip'ler PostgreSQL'e özgü 13 test ve kapsam dışı 3 testtir. Yerel PostgreSQL servisi çalışmadığından burada yeni PostgreSQL sonucu iddia edilmiyor. Mevcut uzak PostgreSQL CI sonuçları yukarıda SHA'larıyla verildi.
- `ruff.txt`: `python -m ruff check 03_Application/src --select E4,E7,E9,F` başarılı.
- `migrations.txt`: `makemigrations --check --dry-run` → **No changes detected**.
- `coverage-gate.txt`, `coverage-summary.json`: mevcut kapsam ayarı/kapısıyla **%95,03 satır / %83,33 dal**, başarılı. Satır ölçümü statement olarak sunulmaz.

Ortam `.venv314` / Python 3.14 / Django 5.2.20 / SQLite. İzole test veritabanları kullanıldı; gerçek kullanıcı verisiyle işlem yapılmadı. Bu tur performans, 20 tarayıcı senaryosu ve insan kullanılabilirlik ölçümü gereksiz yere tekrar edilmedi. Yerel tarayıcı ikilileri ve PostgreSQL servisi bu oturumda hazır değildi; mevcut başarılı uzak koşular yeni yerel düzeltmenin uzak CI kanıtı gibi sunulmaz. Yeni yerel commit/çalışma için push izni verilmediğinden yeni GitHub koşusu yoktur.

## 5. Entegrasyon ve sürüm riskleri

1. **PR #2'yi ortak sürümün üzerine taşımayın.** Eski kaynak dalı yeni doğrulama, rol/servis kontrolleri, ortak CSS ve filtre tasarımını içermez. Main PR #3'ü zaten içeriyor; eski dosyaların doğrudan kopyalanması gerilemeye yol açabilir. PR #2'nin tarihli review kaydı korunup kapanış/başka PR'ye taşınma kararı ekipçe açıklanmalı; bunu bizim yerimize otomatik yapmadım.
2. **PR #4 ve yerel R1/R2 aynı çözümü içeriyor.** Ayrı iki düzeltmeymiş gibi sırayla uygulamak yerine ortak kod eşitliği kontrol edilmeli. Bizim ilave parola/aksiyon regresyonumuz korunmalı. Bu oturumda PR #4 birleştirilmedi veya source dalına commit atılmadı.
3. **Migration grafiği zaten bağlı.** `0005_merge_account_histories` eski iki yaprağı bağlar; `0006/0007` devam eder. Yeni şema değişikliği yok. Eski `0003`ü yeniden üretmek/silmek doğru olmaz. `0007`nin doğrulama sıfırlaması gerçek öğrencilere uygulanmadan önce yedek, posta ve yeniden doğrulama planı gerekir.
4. **Son parola sahipliği düzeltmesi korunmalı.** Eski `consume(token)`/eski şablon geri gelirse e-posta sahibinin seçmediği parola etkinleşebilir. Yeni `consume(token, password)` çağrıları ve yeni parola alanları birlikte taşınmalı. Bu şifre sıfırlama modülü değildir; onaylanan kayıt tamamlama akışıdır.
5. **Eski CSS'yi geri getirmeyin.** Zeynep'in PR #2'sindeki `workspace/profile/faculty-admin.css` sürümleri mevcut token mimarisinde kaldırılmıştır. Bu aşamada arayüz yeniden tasarlanmadı.
6. **Kanıtın kaynak SHA'sı önemli.** PR #4'te `Final-main-cc23887/` performans/kapsam arşivi var. 30 oda/1000 başlangıç rezervasyonu/20 kullanıcı, 309,87 saniye, 7358 istek, sıfır hata, toplam p95 1100 ms; oluşturma p95 1200 ms, takvim p95 240 ms. Bunlar dosyalardan okunan **cc23887** kanıtlarıdır; bu oturumda yeniden ölçülmedi ve yerel son düzeltmenin ölçümü sayılmaz. Bu dosyalar kendi dalımıza kopyalanmadı; kaynağı PR #4'tür.

## 6. Yönerge ve işveren belgesi denetimi

Okunan kaynaklar: `VV FinalProjesi Yonerge (4).pdf` (9 sayfa), Eray ve Tuna'nın sağladığı `Fakülte Çalışma Odası ve Akademisyen Randevu Sistem Gereksinimleri.docx`, görev dağılımı, teslim listesi, PDF metinleri ve XLSX sayfaları. Bu bir içerik/sürüm denetimidir; tüm PDF sayfalarının baskı düzeni yeniden tasarlanmadı.

İşveren belgesi **07.12.2026 v0.1**; kendi sürüm tablosunda v1.0 tarihinin “Belirlenecek” olduğu görülüyor. FR-01–FR-17, NFR-01–NFR-06, BR-01–BR-08, US-01–US-10, UC-01–UC-05 ve E-01–E-07 özgün kapsamıdır. E-posta doğrulama/sıfırlama özgün belgede kapsam dışı; yalnız doğrulama için kullanıcı tarafından bildirilen CR-03 onayı ayrı revizyondur. İmzalı/mesajla belgelenmiş gerçek işveren onayı bulunamadı; “onaylı SRS v1.0” diye yeni belge uydurulmadı. Sonradan eklenen parola sahipliği adımı CR-03 eki ve kabul testleriyle senkronlanmalı.

Yönerge asgari 15 birim, 6 entegrasyon, 8 fonksiyonel sistem, 5 bağımsız UAT ve 5 regresyon; EP/BVA/Decision Table/State Transition tasarımı; %80 statement/%70 branch; tüm FR/NFR izlenebilirliği; en az iki gerçek PR incelemesi; en az bir başarılı/başarısız CI; gerçek Issue takibi; değişiklik ve v1.1; bireysel katkı/AI beyanı ister. Test türlerinin tamamını tek toplamla karşılamış saymadım.

**Tarihler:** Yönergede final teslim **12.12.2026**, sunum **17.12.2026**. Bu rapor teslimden önceki günün durumudur. Git etiketleri `v1.0`, `v1.1` mevcut; eski etiketler yeni main'i göstermez. Teslimde gerçek final SHA ve etiket/sürüm ilişkisi açıkça belirtilmeli; etiketler geriye dönük taşınmamalı.

### Mevcut, eksik, taslak veya güncellenecek teslimler

- **Vision/SRS/US/UC:** `01_Requirements/Project_Vision.pdf`, `SRS_v0.1.pdf`, `User_Stories.pdf`, `Use_Case_Specs.pdf` **mevcut özgün sürümler**. `SRS_CR03_Revision.pdf` **mevcut revizyon taslağı**; henüz doğrulamada yeni parola seçimini anlatan final işveren sürümü değil. Yönergedeki literal `SRS.pdf`/onaylı v1.0 yok; dosyayı yalnız yeniden adlandırmak onay eksikliğini gidermez.
- **Requirements Review:** `01_Requirements/Requirements_Review.pdf` **mevcut ama onay/karar kapanışı bekleyen taslak**. İçeriği v0.1'den aktarılmış ve gerçek v1.0 onayının beklendiğini söylüyor. Konu onayı ve işverenin iki üyeli inceleme/karar kanıtı repoda doğrulanamadı.
- **STP ve Risk:** `02_Test_Planning/Software_Test_Plan.pdf`, `Risk_Analysis.xlsx` **mevcut; final sürüm ve yeni güvenlik riskleriyle senkronlanmalı**. Risk ve CR-03 sayfaları dolu. İlk STP ve uygulama aynı ilk `61ced3e` commitinde görülüyor; Git geçmişi, yönergenin “ilk test planı koddan önce repoda” sırasını ayrıca kanıtlamıyor. Eski tarih/commit uydurulmadan gerçek süreç açıklanmalı.
- **Test Cases ve Test Data:** `Test_Cases.xlsx`, `Test_Data/scenarios.json` **mevcut**. EP/BVA/karar/durum tasarımı sayfası ve sürümlü yürütme sayfaları var. Son Aşama 3 CR03 yürütme sayfası 184 satırdır; yeni parola/Windows ve bu oturumdaki hesap güvenliği senaryoları son test sayılarıyla aynı sürümde değil. **Güncel yürütme satırı/kanıt ekleri gerekir**, eski sonuçlar silinmemeli.
- **RTM:** `Traceability_Matrix.xlsx`, Improvement/Integration/Stage3 JSON ekleri **mevcut**. CR03 sayfası 113 satırdır; bu tüm kimlikler içindir, 113 ayrı FR/NFR anlamına gelmez. Yeni parola adımı ve R1/R2 regresyonları test kimliği/kanıtına bağlanmalı. NFR-04/BG-02 insan ölçümü olmadan %100 tamamlanmış gereksinim kapsamı ilan edilemez.
- **Code Review:** `04_Static_Verification/Code_Review_Report.pdf`, `Improvement_Review.pdf`, `CODE_REVIEW_PR2.md` **mevcut**. Kendi dalımızdaki PDF daha eski insan incelemesi bekleme durumunu içeriyor. Zeynep PR #4'te `2e29471` ile aynı PDF'yi gerçek GitHub bağlantılarıyla güncellemiş; **o sürüm henüz kendi dalımızda/main'de değil**. Nihai PDF, PR #2/#3/#4 durumlarını ve açık kapanışları yansıtmalı. Bu denetim yeni bir sahte review göndermedi.
- **Statik analiz:** `Static_Analysis_Report.pdf` ve ham araç klasörleri **mevcut, tarihli kanıt**. LOC/karmaşıklık/bakım yapılabilirlik gibi en az üç metrik için önceki kanıtlar var. Final kaynak SHA'sı ve yeni kod kapsamıyla ilişki güncellenmeli; ölçülmemiş tekrar/code-smell değeri uydurulmamalı.
- **Dinamik raporlar:** `05_Dynamic_Testing/Unit_Test_Report.pdf`, `Integration_Test_Report.pdf`, `System_Test_Report.pdf`, `Coverage_Report/` **mevcut ama final koddan eski**. CI-F401 ve Asama4 hamları eklenmeli; birim/entegrasyon/sistem sayıları ayrı verilmeli. Yeni satır kapsamı statement diye etiketlenmemeli. Yeni performans döngüsü gerekmiyor; PR #4'teki main ölçümünün SHA'sıyla ilişkilendirilmesi yeterli değerlendirme konusu.
- **UAT:** `06_Validation/UAT_Report.pdf` **boş yürütme formu / Not Run**, tamamlanmış kabul raporu değil. Değerlendirici grup, tarih, sürüm, gerçek sonuç, kanıt ve kabul kararı bekliyor.
- **Kullanılabilirlik:** `Usability_Test_Plan.pdf`, `DEGERLENDIRME_KAYDI.md` **mevcut plan/form**. Beş ilk kullanıcıyla üç ana görev için süre/hata/yardımsız başarı alanları boş. CR-03 ek görevi ana üç görev eşiğiyle karıştırılmamalı. NFR-04 ve BG-02 kapanmadı.
- **Hata kaydı:** `07_Defect_Management/Bug_Report.xlsx`, gerçek önceki Issue ve `CI_F401_FIX.md` **mevcut**. Son düzeltmelerin Bug ID, severity/priority, sorumlu, kaynak/düzeltme SHA'sı, retest ve Issue bağlantıları final XLSX'te güncellenmeli. PR satır yorumu tek başına yönergenin Issue kaydı değildir; bu oturumda yetkisiz dış kayıt açılmadı.
- **Değişiklik/regresyon:** `Change_Request.pdf`, `Change_Request_CR03.pdf`, `Regression_Test_Report.pdf` **mevcut tarihli kayıt**. Son parola sahipliği ve R1/R2 etkileri, önce/sonra sonuçları ve ayrı retest/regresyon kanıtları eklenmeli. Gerçek işveren onay alanı hâlâ eksik. v1.1 etiketinin geçmişte olması son değişikliklerin ve bağımsız UAT'ın tamamlandığı anlamına gelmez.
- **Kalite/V&V özeti:** `08_Final_Assessment/Quality_Metrics_Report.pdf`, `VV_Summary_Report.pdf`, `Stage3_Verification_Report.pdf` **mevcut ama final için güncellenecek**. Örneğin mevcut kalite PDF'sinde eski 127 PostgreSQL Pass ve insan PR incelemesi bekliyor ifadeleri var; güncel repo durumunu tek başına anlatmıyor. Yeni testler, CI ve kalan insan işleri; doğrulama ile geçerleme ayrımı; pay/payda ve açık riskler final sürüme eklenmeli.
- **Bireysel katkı:** `Individual_Contributions.pdf` **mevcut, kişisel açıklama/onay alanları eksik**. Git yazarları ve PR review'ları artık somut kanıt; özellikle `cc48002` ve `a5a1f35` Zeynep katkısıdır. Commit sayısı veya AI üretimi kişisel katkı yerine kullanılamaz; her öğrenci kendi sorumluluklarını doğrulamalı. `TEAM_TASK_DISTRIBUTION.md` planı bu nedenle değiştirilmedi.
- **AI beyanı:** `AI_Usage_Declaration.pdf`, `AI_USAGE_LOG.md` **mevcut**. PDF eski oturumları anlatıyor; son UI, CI, karşılıklı review, Zeynep'in düzeltmeleri ve bu uyarlama/denetim eklentileriyle dürüstçe güncellenmeli. Onay/insan katkısı AI tarafından imzalanamaz.
- **README/CI/GitHub teslimi:** kurulum/çalıştırma/test komutları, ayrı demo talimatı, iş akışları, başarılı/başarısız gerçek CI ve v1.0/v1.1 etiketleri **mevcut**. Ders sorumlusu erişimi doğrulanmalı; son teslim SHA'sı netleştirilmeli. Eski “push/insan PR incelemesi bekliyor” kayıtları tarihli kanıttır, güncel teslim durumuyla karıştırılmamalı.

Fiziksel PDF/XLSX dosyalarının çoğu vardır; asıl açıklar **onaylı final gereksinim sürümü, gerçek kabul yürütmesi ve final SHA ile senkron içerik**tir. Bu oturumda sırf eksik görünmesin diye yeni PDF/XLSX veya imzalı belge üretilmedi.

## 7. Gerçek insan katılımı ve kalan sıra

**Gerçekleşmiş:** Dilara'nın PR #2'deki incelemesi; Zeynep'in PR #3'te değişiklik talebi ve son APPROVED incelemesi. Bunlar artık “hiç insan incelemesi yok” diye listelenemez. PR #2 bulgu kapanışı ve PR #4 için nihai insan değerlendirmesi ise hâlâ bekliyor.

**Bekleyen işler:**

1. Eray/Tuna ile gerçek v0.1 inceleme kararları, kapsam revizyonu/CR-03 ve onaylı v1.0 kanıtı. Uygun gerçek mesaj/tarih/imza eklenmeli; kullanıcı tarafından daha önce bildirilen sözlü onay, belgeli imza gibi gösterilmemeli.
2. Ders sorumlusunun eşleştirdiği bağımsız grupla en az beş UAT senaryosu. Değerlendirici kimliği, Given–When–Then, gerçek Pass/Fail, ekran/kanıt ve kabul/koşullu kabul/ret kararı gerekir. Geliştirici UI kontrolü veya Zeynep'in code review'u bunun yerine geçmez.
3. Beş ilk kullanıcıyla rezervasyon, iptal ve randevu; her görevde en az 4/5 kişinin ≤180 saniyede yardımsız başarısı, hata ve geri bildirim ölçümü. Bu yapılmadan NFR-04/BG-02 kapatılamaz.
4. Mevcut yetkili SMTP/HTTPS ortamında gerçek teslim ve hata denemesi; token/parola kanıtlardan gizlenmeli. Gerçek öğrencileri etkileyen geçiş öncesi veri yedeği ve bildirim/yeniden doğrulama planı. Servis satın alınmadı; bu görev mevcut yetkili ortam gerektirir.
5. Her iki öğrencinin bireysel katkı ve AI kullanım beyanını kendi adına kontrol edip final belgelerine koyması; canlı sunumda kod/test açıklaması.
6. PR #2/#4 ve yerel aynı düzeltmeler için ekipçe tek entegrasyon yolu, final SHA ve öğretim elemanı erişimi seçilmeli. PR #3 zaten merged olduğundan yeni yerel değişiklikleri o eski PR'nin açık devamı sanmamak gerekir. Bu oturumdaki yerel düzeltmenin push'u ve sonraki entegrasyon için ayrıca kullanıcı onayı gerekir.
7. Teknik sonuçlar ve bu insan faaliyetleri tamamlandıktan sonra test/RTM/hata/regresyon/kalite/V&V ve review PDF/XLSX'leri son gerçek sürüme senkronlamak; varsa açık Not Run/Blocked/Fail ve riskleri gizlemeden teslim etmek.

**Bu rapor bir işveren kabulü veya GitHub onayı değildir.** Yeni özellik/arayüz eklenmedi; Zeynep'in dalı veya main değiştirilmedi. Bu oturumda push ve merge yapılmadı.

Yerel uygulama düzeltme commit’i: `6278a59`. Bu commit ve rapor henüz uzak dalda değildir; yerel kaynak için başarılı CI sonucu iddia edilmez.

## 12.12.2026 — İki kaynak belgeye göre finali tamamlama planı

### Kaynak ve güncellik kontrolü

Kullanıcının Downloads klasöründen gönderdiği `Fakülte Çalışma Odası ve Akademisyen Randevu Sistem Gereksinimleri.docx`, depodaki özgün dosyayla birebir aynıdır (SHA-256 `854e6ce0a481624f266757e381300acac24630ef86de24f4ef59d5aa26d7eff8`). `VV FinalProjesi Yonerge (2).pdf` metni, depodaki `(4).pdf` metniyle aynıdır. Yönergede son teslim 12.12.2026, sunum 17.12.2026; teslim saati bu belgede belirtilmiyor. Bu kaynaklar değerlendirmenin ölçütüdür; içlerindeki iş akışları kendiliğinden GitHub'a yazma/merge veya insan adına onay verme yetkisi sayılmadı.

Git fetch sonrası main hâlâ `cc23887`, uzak Dilara dalı `cc48002`. Yerel tamamlanmış düzeltmeler `6278a59`, denetim raporu `c326d68` içindedir. PR #3 birleştirilmiş; PR #2 ve #4 hâlâ açıktır. Önceden üretilen yerel dosyalar, NFR-04 kanıtları ve günlük değişikliği korunmuştur. Bu planlama sırasında kaynak kod değiştirilmedi, testler tekrar çalıştırılmadı, push/merge yapılmadı.

### Ne kadar ilerledik?

Tek bir “ödev tamamlanma yüzdesi” vermek yanıltıcı olur: kod/test kapsamı, gereksinim kapsamı ve insan kabulü farklı ölçülerdir. Durum:

- **İşveren analizi ve ilk planlama:** belge/test tasarımı/RTM altyapısı mevcut; onaylı v1.0 ve değişiklik onayının gerçek kanıtı eksik. İlk planın koddan önce Git'e kaydı ayrıca gösterilemiyor; geçmiş kayıtlar geriye tarihlenmemeli.
- **Çalışan uygulama:** üç rolün ana işlevleri ve güvenlik düzeltmeleri mevcut. Yeni özellik veya yeni tasarım ihtiyacı yok; son yerel düzeltmelerin tek teslim sürümüne alınması ve açık PR'ların durumunun netleştirilmesi gerekiyor.
- **Teknik doğrulama:** birim/entegrasyon/sistem, statik analiz, PostgreSQL ve tarayıcı CI, yük testi, hata/regresyon kanıtları mevcut. Son yerel koşu 181 Pass / 0 Fail / 16 beklenen Skip; satır %95,03, dal %83,33. Bunlar kaynak/sürüm bazında raporlanacak; bütün sonuçlar tek bir koşu gibi toplanmayacak.
- **NFR-04:** otomatik arayüzde 15/15 işlem geçti. Gerçek beş katılımcının süre/geri bildirimi henüz kaydedilmedi; gereksinim kabul edilmiş değil. Yeni kayıt formu ve rapor `06_Validation/` altında hazırdır.
- **Bağımsız UAT:** form var, gerçek değerlendirici gruptan beş senaryolu kabul sonucu yok.
- **İnsan kod incelemesi:** karşılıklı GitHub incelemeleri yapılmış. Eksik olan bunları yeniden yapmak değil, açık bulguların doğru dal/PR üzerinde kapanışı ve final PDF'ye aktarımı.
- **Final dokümantasyonu:** dosyaların çoğu var; bir kısmı eski sürümü anlatıyor veya boş onay formu. Sıfırdan belge paketi üretmek yerine final SHA ve gerçek sonuçlarla güncelleme gerekli.

### Uygulanacak sıra ve tamamlanma ölçütleri

**1. Teslim sürümünü sabitleme — geliştirici ekip, önce teknik hazırlık.** Zeynep'in PR #4'ündeki düzeltmelerle yerel R1/R2 düzeltmelerinin aynı olduğu kontrol edilmiş durumda. Tek entegrasyon yolu seçilmeli; ek parola/toplu işlem regresyonu korunmalı. PR #2'deki eski dosyalar yeni sürümün üzerine kopyalanmamalı. Kullanıcı incelemesi/onayı olmadan push/merge yok. Çıkış ölçütü: hangi commitin test edileceği belli, gerekli güvenlik düzeltmeleri o sürümde, eski PR'lar için ekipçe açıklanmış durum mevcut.

**2. Üç insan işini paralel başlatma — en yüksek öncelik.** Bunlar son saatlere bırakılmamalı:

- **Eray ve Tuna:** gereksinim inceleme kararları, CR-03 kapsamı ve son kayıt tamamlama adımını gözden geçirip gerçek onay kanıtını verir. Önceden verilmiş gerçek onay varsa tekrar istenmez; tarihli mesaj/belge bağlanır. Çıkış: onaylı SRS/karar kaydı; onaylanan ve kapsam dışı kalan özellikler açık.
- **Beş katılımcı:** K01–K05 için üç görevi yardımsız uygular. Hazırlanan form süreyi ve yardım durumunu kaydeder; test sonunda “Kullanırken zorlandığın bir yer oldu mu?” yanıtı alınır. Her görev ayrı: en az 4/5 kişi ve ≤180 saniye. Ölçüm gelmeden sonuç doldurulmaz. Çıkış: 15 gerçek görev kaydı ve beş gerçek geri bildirim. Otomatik kayıtlar bunların yerine geçmez.
- **Hocanın eşleştirdiği bağımsız grup:** mevcut beş UAT senaryosunu test edilen sürümde çalıştırıp gerçek sonuç/kanıt ve kabul kararını kendi adına kaydeder. Çıkış: tamamlanmış UAT raporu. İşveren onayı ve beş kişilik kullanılabilirlik, bağımsız ders UAT'ıyla aynı faaliyet değildir.

**3. İnsan bulgularını kapatma — geliştirici ekip.** Katılımcı/UAT sonucu gerçek hata gösterirse yalnız gerekli düzeltme yapılır; Issue/Bug ID ve gereksinim ilişkisi kurulur. Önce aynı hatanın retest'i, sonra etkilenebilecek en az beş mevcut testin regresyonu raporlanır. Sırf hata sayısını artırmak için kayıt açılmaz. Kabulü etkileyen kod değişmişse ilgili görev yeniden değerlendirilir; ilk sonuç silinmez.

**4. Final sürümün teknik kontrolü — hazırlık otomatik yapılabilir.** Sürüm sabitlenince statik analiz/migration, gerekli PostgreSQL testleri, kapsam kapısı ve ilgili tarayıcı akışları o SHA için doğrulanır. Başarılı ve başarısız mevcut CI örnekleri teslimde açıklanır. Aynı sürümde geçmiş kanıt geçerliyse test gereksiz yere tekrarlanmaz; yük koşusu ancak değişiklik mevcut performans kanıtını geçersiz kılıyorsa yenilenir. Çıkış: final SHA'ya bağlı gerçek komut/ortam/Pass–Fail–Skip ve açık risk kaydı. Satır kapsamı statement/deyim kapsamı diye sunulmaz.

**5. Mevcut belgeleri tek sürümle eşleme — planlanan görev sahipleri + ortak kontrol.** Yeniden üretilecek belge sayısını artırmadan:

- `01_Requirements/`: onaylı SRS, Requirements Review kararları ve CR-03 eki; ilgili User Stories/Use Cases.
- `02_Test_Planning/`: STP/risk güncellemesi; Test Cases'te son yürütmeler; RTM'de tüm FR/NFR/AC ve yeni güvenlik/parola testleri. İlk/önceki sürümler korunur.
- `04_Static_Verification/`: gerçek PR inceleme/yanıt/düzeltme bağlantıları ve final statik metrikleri.
- `05_Dynamic_Testing/`: Unit/Integration/System ve kapsam raporları; test seviyeleri ayrı, ham çıktılara bağlantılı.
- `06_Validation/`: gerçek UAT ve NFR-04 sonuçları; otomatik ve insan ölçümleri açıkça ayrı.
- `07_Defect_Management/`: gerçek Issue bağlantılı Bug Report, Change Request ve retest/regresyon kayıtları.
- `08_Final_Assessment/`: güncel kalite metrikleri ve V&V özeti; açık Not Run/Fail/Blocked ve kalan riskler; her öğrencinin onaylayacağı bireysel katkı ve güncel kullanım beyanı.

Çıkış: PDF/XLSX/README aynı final sürümüne işaret ediyor; “dosya var” yerine içerik ve kanıt tamamlığı doğrulanmış. Mevcut `TEAM_TASK_DISTRIBUTION.md` planı korunur; gerçekleşen bireysel katkıyı öğrenciler kendi adlarına doğrular.

**6. Teslim paketi ve sunum — öğrenciler.** Depo erişimi, kurulabilirlik, README bağlantıları, gerçek final SHA ve v1.0/v1.1 etiketi ilişkisi kontrol edilir. Eski etiketler yeni commitlere taşınmaz. Onay sonrası gerekli uzak işlemler öğrencinin izniyle yapılır. 17 Aralık sunumunda uygulama, canlı test, CI, gerçek hata/düzeltme ve kalite metrikleri için kısa prova yapılır; iki öğrenci de sorumlu olduğu kodu açıklayabilmeli.

### Şimdi tamamlamak için öncelik

Yeni geliştirme açılmayacak. Birinci teknik iş teslim sürümünü netleştirmek; onunla paralel olarak gerçek NFR-04 ölçümleri, bağımsız UAT ve işveren onay kanıtını toplamak. Ardından bu sonuçlarla mevcut belgeler güncellenip son kontrol yapılacak. İnsan faaliyetleri tamamlanamıyorsa raporda Not Run ve gerekçesi açık bırakılır; otomatik başarıdan insan kabulü üretilmez.

## Final güncellemesi — 12.12.2026

PR #4 için Dilara'nın gerçek onayı artık mevcut: https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/pull/4#pullrequestreview-6306909030 (12.12.2026 00:29:03 Türkiye). PR açık, merge yapılmadı. Kullanıcı tarafından K01–K05 süreleri iletildi; bütün görevler süre bakımından 5/5, fakat tarih/sürüm/ilk kullanım/yardımsızlık ve geri bildirim teyidi eksik. “Hiç ölçüm yok” tarihsel ifadesi güncel durum değildir. Son PostgreSQL 194 Pass/3 Skip, SQLite 181 Pass/16 Skip; iki tarayıcıda 20'şer Pass. Satır %95,20, dal %84,07. Güncel kabul kararı ve belgeler FINAL_AUDIT_REPORT.md ve FINAL_TESLIM_TAKIP.md içindedir. Son kullanıcı talebi kendi dalımıza push'u yetkilendirir; önceki push yapılmadı ifadeleri kendi tarihli oturumlarını anlatır.
