> Güncel teslim notu: 12.12.2026 güncel durum: işverenlerin ortak nihai kararı Kabul. SRS v1.0, RR-01–RR-05 ve CR-03 onaylıdır. Bağımsız UAT 5 Pass / 0 Fail / 0 Blocked / 0 Not Run; yeniden değerlendirmede yeni bağımsız test yapılmadı. Gerçek Gmail teslimi, doğrulama ve öğrenci girişi teyit edildi; tekrar gönderim yapılmadı. PR #22 ve #23 main dalına birleştirildi. Main referansı cac06977943f95adf7e92ff0e5ab1191b9459ebc. Merge sonrası CI #54 başarılı (test, Chromium, Firefox). v1.1-teslim.2 bu main commit’ini gösterir. Bu belge düzeltmeleri ayrı PR ile sunulur; mevcut etiketler değişmez. Yeni nihai etiket ancak düzeltme PR’sinin merge işleminden sonra oluşturulabilir.
> Aşağıdaki önceki aşama ve inceleme kayıtları tarihseldir; eski bekleyen işlemler güncel yapılacaklar listesi değildir.

# GEREKSİNİM BOŞLUK, BELİRSİZLİK VE TUTARSIZLIK ANALİZİ

> **Belge Türü:** Aşama 1 — Geliştirici / QA Ekibi Ön İnceleme Girdisi  
> **İncelenen Kaynak Belge:** `Fakülte Çalışma Odası ve Akademisyen Randevu Sistem Gereksinimleri.docx` (**Sürüm v0.1**, 07.12.2026)  
> **Önemli Not:** Bu belge işveren ekibinin (Eray Selçuk Erna, Tunahan Karabulut) sorumluluğundaki resmi `Requirements_Review.pdf` yerine **geçmez** ve resmi **v1.0** sürümünü oluşturmaz. Geliştirici ve QA ekibi olarak (Zeynep Bahar Evcil, Dilara Bebek) v0.1 taslağında tespit ettiğimiz teknik belirsizlikleri, tutarsızlıkları ve eksiklikleri işveren ekibine geri bildirim sağlamak amacıyla raporlamaktadır.

---

## 1. Belge Olgunluk Durumu

1. İşveren belgesi şu anda **v0.1** taslak sürümündedir.
2. Bölüm 5 (**Requirements Review**) içindeki **Tablo 16** (İnceleme kontrol listesi — *Sonuç ve gerekçe* sütunu) ve **Tablo 17** (İnceleme bulguları — `RR-01`..`RR-03`) henüz **boştur**.
3. Yönerge Bölüm 2.5 uyarınca işveren ekibi v0.1 üzerinde inceleme yapıp **v1.0** sürümünü yayımlamalı, hem v0.1 hem v1.0 sürümleri `01_Requirements/` altında ayrı PDF olarak korunmalıdır.
4. İşveren onayı gelene kadar geliştirici ekip gereksinimleri kendi kararıyla değiştirmeyecek; aşağıda listelenen belirsizlikler için işveren ekibinden yazılı netleştirme talep edilecektir.

---

## 2. Tespit Edilen Boşluklar, Tutarsızlıklar ve Belirsizlikler

| Bulgu ID | Kategori | İlgili Gereksinim / Bölüm | Tespit Edilen Sorun | Geliştirici / QA Önerisi (İşveren Onayına Sunulacak) | Öncelik |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **GAP-01** | Tutarsızlık | Tablo 5 ("Aktif rezervasyon"), Tablo 9 (`Aktif → Tamamlandı`), BR-06, FR-14, FR-15 | Tablo 5 "Aktif rezervasyon"u *"Durumu Aktif olan ve **henüz başlamamış** rezervasyon"* olarak tanımlarken, Tablo 9 `Aktif → Tamamlandı` geçişinin **bitiş saati geçtiğinde** olacağını belirtmektedir. Başlamış ancak henüz bitmemiş (devam eden) bir rezervasyonun durumu `Aktif` iken BR-06 (en fazla 2 aktif rezervasyon), FR-14 (oda silme engeli) ve FR-15 (oda kapatmada iptal) kurallarına dahil olup olmadığı çelişkilidir. | "Devam eden" (`start_time <= now < end_time`) rezervasyonların BR-06 kotasına ve FR-14 oda silme engeline **dahil edilmesi**; FR-15 oda kapatma işleminde ise yalnızca henüz başlamamış (veya devam eden dahil) rezervasyonların iptal edilmesinin açıkça belirtilmesi önerilir. | **Yüksek** |
| **GAP-02** | Eksiklik / Belirsizlik | FR-10, Tablo 9 | FR-10, randevusu olan bir ofis saati bloğu **silindiğinde** randevuların `İptal Edildi` olacağını belirtmektedir. Ancak mevcut `Talep Edildi` veya `Onaylandı` randevusu olan bir blok **düzenlendiğinde** (ör. süre kısaltıldığında veya saat kaydırıldığında) kapsam dışında kalan randevuların ne olacağı tanımlanmamıştır. | Düzenleme sonucu mevcut randevu dilimini etkileyen blok değişikliğinin engellenmesi **veya** etkilenen randevuların silme işlemindeki gibi `İptal Edildi` durumuna geçirilip akademisyenden onay istenmesi netleştirilmelidir. | **Yüksek** |
| **GAP-03** | Eksiklik | FR-10 | Ofis saati bloğu ekleme/düzenleme/silme için **tarih sınırı** belirtilmemiştir. Akademisyen geçmiş bir güne veya başlamış bir saate ofis saati bloğu ekleyebilir mi? Geçmiş bir bloğu silebilir mi? Ayrıca randevulu bloğu silmek için akademisyene yönelik bir zaman sınırı var mıdır? | Yalnızca ileri tarihli (henüz başlamamış) ofis saati bloklarının eklenebilmesi/düzenlenebilmesi; geçmiş blokların düzenlenip silinememesi önerilir. | **Yüksek** |
| **GAP-04** | Eksiklik / Tutarsızlık | FR-16, UC-04 (Adım 1), FR-14 | UC-04 Adım 1'de *"Öğrenci **fakülteyi ve akademisyeni** seçer"* denmektedir; ancak FR-16 akademisyen hesabı oluşturulurken **fakülte ataması** yapılacağını belirtmemektedir. Ayrıca FR-14 yalnızca *"Odası olan fakülte silinememelidir"* demekte, akademisyeni bağlı olan fakültenin silinip silinemeyeceğini belirtmemektedir. | Akademisyen modelinde `fakülte` alanının zorunlu tutulması ve akademisyeni bulunan fakültenin de (odası olan fakülte gibi) silinmesinin engellenmesi önerilir. | **Yüksek** |
| **GAP-05** | Belirsizlik | FR-16, FR-01 | Yönetici tarafından açılacak akademisyen hesapları için **e-posta uzantısı kuralı** (ör. `@universite.edu.tr` mi, serbest e-posta mı?) ve **şifre kuralı** (FR-01'deki 8–20 karakter, ≥1 harf & ≥1 rakam kuralı geçerli mi?) belirtilmemiştir. | Akademisyen hesaplarında geçerli e-posta formatı (isteğe bağlı ayarlanabilir akademisyen uzantısı) ve FR-01 ile aynı şifre kuralının uygulanması önerilir. | **Orta** |
| **GAP-06** | Eksiklik | FR-16 | Yönetici bir öğrenci veya akademisyen hesabını **pasifleştirdiğinde**: (a) kullanıcının açık oturumu hemen sonlandırılmalı mı, (b) öğrencinin ileri tarihli `Aktif` rezervasyonları ve bekleyen/onaylı randevuları ne olur, (c) akademisyenin gelecek ofis saatleri ve randevuları ne olur? Belirtilmemiştir. | Pasifleştirilen kullanıcının aktif oturumunun bir sonraki istekte sonlandırılması; mevcut rezervasyon/randevuların korunup korunmayacağının (veya otomatik iptal edilip edilmeyeceğinin) işveren tarafından netleştirilmesi önerilir. | **Orta** |
| **GAP-07** | Belirsizlik | FR-07, BR-04, FR-14 | FR-14 oda kapasitesini **1–12** olarak tanımlar. Kapasitesi **1** olan bir odada BR-04'e göre ekip rezervasyonu (en az 2 kişi) yapılamaz. Ayrıca **Bireysel** rezervasyonda kişi sayısının otomatik `1` mi olacağı açıkça yazılmamıştır. | Bireysel rezervasyonda kişi sayısının sabit `1` olması; kapasitesi `1` olan odada ekip rezervasyonu seçildiğinde anlaşılır Türkçe uyarı ile reddedilmesi önerilir. | **Orta** |
| **GAP-08** | Belirsizlik | BR-03, AC-03.3 | BR-03 *"Başlamış bir dilim seçilemez"* der; AC-03.3 saat 14:30 için 14:00 ve öncesinin seçilemeyeceğini örnekler. Tam **14:00:00** anında 14:00 dilimi başlamış kabul edilip kapatılmalı mıdır? Ayrıca BR-03'teki "bugün + 7 gün" ifadesi toplam 8 takvim günü (Bugün dahil) anlamına gelmektedir (sınır değer tablosu bunu desteklemektedir). | `slot_start <= now` (14:00:00 dahil seçilemez) ve `today <= date <= today + 7 days` sınırlarının v1.0'da kesinleştirilmesi önerilir. | **Orta** |
| **GAP-09** | Eksiklik | FR-11, BR-07 | FR-11'de (a) geçmiş/başlamış randevu dilimine talep engeli, (b) öğrencinin aynı saat diliminde **farklı** akademisyenlerden çakışan randevu alıp alamayacağı, (c) aynı saatte hem oda rezervasyonu hem akademisyen randevusu alıp alamayacağı belirtilmemiştir. | Başlamış randevu dilimine talebin engellenmesi (`slot_start <= now`); diğer iki durumun (farklı akademisyen/oda çakışması) kapsamda kısıt olup olmadığının işverence onaylanması önerilir. | **Orta** |
| **GAP-10** | Belirsizlik | FR-03, BR-08 | Hesap 5. hatalı denemede 15 dakika kilitlendiğinde: (a) kilit süresinde yapılan 6. hatalı deneme 15 dakikalık süreyi **sıfırlar mı**, (b) 15 dakika dolduktan sonra sayaç **0'a mı döner**? | Sabit 15 dakikalık pencere (kilit sırasında süre uzamaz) ve kilit süresi dolduğunda sayacın 0'a sıfırlanması önerilir. | **Orta** |
| **GAP-11** | Belirsizlik | FR-01 | Ad ve soyad alanlarının min/maks karakter uzunluğu, e-posta adresinin büyük/küçük harf duyarsızlığı (case-insensitive) ve şifrede Türkçe harflerin (`ç, ğ, ı, İ, ö, ş, ü`) "harf" sayılıp sayılmadığı belirtilmemiştir. | E-postaların küçük harfe normalize edilmesi (`lower().strip()`), Ad/Soyad için 2–50 karakter, şifrede Unicode harf (`any(c.isalpha())`) + rakam (`any(c.isdigit())`) kontrolü önerilir. | **Düşük** |
| **GAP-12** | Eksiklik (AC İzlenebilirliği) | US-02, US-06, US-09, US-10 | Tüm FR'ler bir User Story'ye bağlıdır; ancak bazı FR alt işlevleri için AC tanımlanmamıştır: **FR-02** (çıkış/logout), **FR-10** (ofis saati düzenleme ve silme + randevu iptali), **FR-14** (fakülte CRUD, oda düzenleme/silme, silme engelleri), **FR-15** (kapalı odayı yeniden açma), **FR-16** (pasif hesabı yeniden açma). | İşveren v1.0'da eksik AC'leri ekleyebilir; eklenmese bile geliştirici/QA ekibi bu alt işlevlerin tamamı için `Test_Cases.xlsx` ve `Traceability_Matrix.xlsx` içinde test senaryosu oluşturacaktır. | **Orta** |
| **GAP-13** | Eksiklik | FR-17, NFR-01 | NFR-01 test veritabanında ≥ 1.000 rezervasyon bulunmasını zorunlu kılar. FR-17 (Yönetici tüm rezervasyonları listeleme) için **sayfalama (pagination)** belirtilmemiştir; 1.000+ kaydın tek sayfada basılması performansı olumsuz etkiler. | Yönetici rezervasyon listesinde sayfalama (ör. sayfa başına 25/50 kayıt) uygulanması önerilir. | **Düşük** |
| **GAP-14** | Belirsizlik (Doğrulama Yöntemi) | NFR-04, BG-02, Yönerge 5.2 | Yönerge Bölüm 5.2 kullanılabilirlik testi için *"en az üç kullanıcı görevi, tamamlama/hata ve geri bildirim"* ister; işveren NFR-04/BG-02 ise *"ilk kez kullanan en az 5 kişiden en az 4'ü, her görev ≤ 3 dk"* şartı koyar. | 5 bağımsız katılımcı (gerçek kişisel veri kaydedilmeden, anonim `Katılımcı-1..5` kodlarıyla) ile 3 görev (rezervasyon, iptal, randevu talebi) üzerinden kronometreli kullanılabilirlik testi yürütülecektir. | **Orta** |

---

## 3. Yönerge ile İşveren Belgesi Arasındaki Süreç ve Sorumluluk Ayrımı

İki belge arasında **teknik çelişki yoktur**; ancak ders süreci gereği iki kritik nokta netleştirilmelidir:

1. **Belge Sahipliği (`01_Requirements/`):**
   - `Fakülte Çalışma Odası ve Akademisyen Randevu Sistem Gereksinimleri.docx` içindeki 5 bölüm (Vision, SRS, User Stories, Use Cases, Requirements Review) **İşveren Ekibinin** (Eray Selçuk Erna, Tunahan Karabulut) sorumluluğundadır.
   - Teslim klasörü olan `01_Requirements/` içinde her bölümün ayrı PDF (`Project_Vision.pdf`, `SRS_v0.1.pdf`, `SRS_v1.0.pdf`, `User_Stories.pdf`, `Use_Case_Specs.pdf`, `Requirements_Review.pdf`) olarak saklanması gerekmektedir. İşveren ekibinden **v1.0** ve **Requirements_Review** çıktıları teslim alınmalıdır.
2. **Takvim Sıkışıklığı (Kritik Risk):**
   - İşveren v0.1 belgesi **07.12.2026** tarihlidir.
   - Bugün **08.12.2026**, final teslim tarihi ise **12.12.2026**'dır (**4 gün**).
   - Yönerge Bölüm 9.1'deki sıralı akış (`SRS ve inceleme → STP/test tasarımı → v1.0 ve testler → çapraz grup UAT → v1.1 ve regresyon → final teslimi`) için işveren ekibinin **Requirements Review (v1.0)** onayını en geç **08.12.2026 akşamı / 09.12.2026 sabahı** vermesi kritik bağımlılıktır.

---

## 4. İşveren Ekibine İletilecek Netleştirme Listesi (Özet)

Geliştirme başlamadan önce (Aşama 2–3 sırasında) Eray Selçuk Erna ve Tunahan Karabulut'tan şu 6 madde için hızlı yazılı onay alınmalıdır:
1. **GAP-01:** Devam eden (başlamış ama bitmemiş) rezervasyonlar BR-06 limitine ve FR-14/FR-15 kontrollerine dahil mi?
2. **GAP-02 & GAP-03:** Randevusu olan ofis saati bloğu düzenlenirse mevcut randevular ne olur? Geçmiş saatlere ofis saati ekleme/silme engellenecek mi?
3. **GAP-04 & GAP-05:** Akademisyenler bir fakülteye bağlı olacak mı? Akademisyen e-posta/şifre kuralları nelerdir?
4. **GAP-06:** Hesap pasifleştirildiğinde mevcut rezervasyon/randevular iptal edilecek mi, korunacak mı?
5. **GAP-07 & GAP-08:** Kapasitesi 1 olan odada ekip rezervasyonu engellenecek mi? `slot_start <= now` kuralı tam saat başı dahil mi?
6. **v1.0 Teslimi:** İşveren Requirements Review (Tablo 16–17) ne zaman tamamlanıp v1.0 PDF'leri paylaşılacak?

## 5. 10 Aralık 2026 teknik inceleme eki

Onaylı v1.0 hâlâ bulunmadı; yukarıdaki bulgular işveren onayı anlamına gelmez. Mevcut güvenli davranışlar README ve `04_Static_Verification/Improvement_Review.pdf` içinde açıklandı. Kaynak belgeye göre 36 AC vardır; önceki analizdeki 35 sayısı düzeltildi. `STUDENT_EMAIL_DOMAIN` ayarlanabilir; mevcut isparta.edu.tr varsayılanı korunmuştur ve işverenin gerçek üniversite uzantısı kararı beklenir.

**GAP-15 — Oda kapasitesi değişikliği:** FR-14 kapasite düzenlemesini tanımlar, ancak mevcut ekip rezervasyonlarının kişi sayısının altına indirilmesi durumunda ne yapılacağını söylemez. Mevcut kayıtlar sessizce iptal edilmedi veya değiştirilmedi; yeni rezervasyonlar güncel oda kapasitesine göre denetlenir. İşveren, geçmiş/geçerli rezervasyonların korunması ile kapasite düşürme engeli arasında karar vermelidir.

**GAP-16 — Geçmiş randevusu olan blok düzenleme:** Canlı randevunun dilimini kaldıran değişiklik engellenir. Terminal geçmiş kayıtlar kendi başlangıç zamanı ve durumunu korur; geçmişi olan gelecekteki bir bloğun yeniden düzenlenmesi için ayrı ürün kararı tanımlı değildir. Tarihçe silinmedi; blok politikası işveren incelemesine bırakıldı.

**GAP-17 — Ortak barındırma güvenliği:** NFR-03 uygulama rol/sahiplik sınırlarını tanımlar. Yerel HTTP çalışması doğrulandı; gerçek HTTPS alanı, sunucu barındırması ve dağıtım onayı bu teslimde verilmemiştir. Ortama bağlı güvenli çerez seçeneği eklenmiştir; üretim dağıtımı veya üretim verisine müdahale yapılmadı.

## 6. Kontrollü entegrasyon eki — 10 Aralık 2026

**GAP-01 uygulama yorumu güncellendi:** Önceki tablodaki “devam eden kaydı kotaya dahil etme” önerisi tarihsel öneridir. Kullanıcının kontrollü entegrasyon talebi doğrultusunda Tablo 5'teki “henüz başlamamış” tanımı BR-06 kotasına uygulanır: `status=active AND starts_at > server_now`. Tam başlangıç anında kota düşer; oda bitene kadar doludur, devam eden kayıt arşivlemeyi engeller. Kapatma gelecekteki kayıtları iptal eder, başlamış kayıtları korur. Başlangıç ±1 mikrosaniye, bitiş sınırı, oda çakışması ve üçüncü gelecek rezervasyon testleri gerçek sonuçlarıyla [entegrasyon raporundadır](05_Dynamic_Testing/INTEGRATION_TEST_REPORT.md). Bu teknik yorum işveren v1.0 onayı sayılmaz; özgün DOCX ve eski kayıtlar değişmedi.

**GAP-18 — Panelden tam yetkili yönetici oluşturma:** Zeynep dalındaki özellik FR-16'nın akademisyen hesabı kapsamını aşar. Rol seçimiyle süper kullanıcı yaratma panelde etkinleştirilmedi; sahte POST reddedilir. İlk yönetici mevcut CLI yoluyla oluşturulur. Ek panel özelliği için işveren kapsam/rol kararı bekler. E-posta doğrulama ve şifre sıfırlama işverenin açık kapsam dışı maddeleridir; etkinleştirilmedi.

## 7. Aşama 3 — onayı öğrenci tarafından bildirilen CR-03

E-posta doğrulaması artık bu talepte bildirilen onayla ayrı teknik revizyondur; önceki kapsam dışı ifadeler tarihsel kayıttır. Gerçek onay mesajı/imzası beklenir. SRS_CR03_Revision.pdf, CR-03_EMAIL_VERIFICATION.md ve Stage3_Traceability.json yeni kimlikleri tanımlar. Şifre sıfırlama/genel bildirim ve GAP-18 yönetici oluşturma hâlâ onaysız/kapsam dışıdır. Resmî kaynakta öğrenci uzantısı @isparta.edu.tr doğrulandı; mevcut varsayılan değişmedi. E-posta sahipliği aktif öğrencilik kanıtı değildir. Önceki belirsizlikler gerçek işveren kararı olmadan kapatılmadı.
