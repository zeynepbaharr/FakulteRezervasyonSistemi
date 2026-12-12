> Güncel teslim notu: 12.12.2026 güncel durum: işverenlerin ortak nihai kararı Kabul. SRS v1.0, RR-01–RR-05 ve CR-03 onaylıdır. Bağımsız UAT 5 Pass / 0 Fail / 0 Blocked / 0 Not Run; yeniden değerlendirmede yeni bağımsız test yapılmadı. Gerçek Gmail teslimi, doğrulama ve öğrenci girişi teyit edildi; tekrar gönderim yapılmadı. PR #22 ve #23 main dalına birleştirildi. Main referansı cac06977943f95adf7e92ff0e5ab1191b9459ebc. Merge sonrası CI #54 başarılı (test, Chromium, Firefox). v1.1-teslim.2 bu main commit’ini gösterir. Bu belge düzeltmeleri ayrı PR ile sunulur; mevcut etiketler değişmez. Yeni nihai etiket ancak düzeltme PR’sinin merge işleminden sonra oluşturulabilir.
> Aşağıdaki önceki aşama ve inceleme kayıtları tarihseldir; eski bekleyen işlemler güncel yapılacaklar listesi değildir.

# PROJE ANALİZİ — Fakülte Çalışma Odası ve Akademisyen Randevu Sistemi

> **10.12.2026 güncel durum:** Aşağıdaki metin 08.12.2026 tarihli plan/analiz kaydıdır. Gerçek uygulama, test ve teslim durumu [iyileştirme değerlendirmesinde](08_Final_Assessment/IMPROVEMENT_ASSESSMENT.md) ve README içinde yer alır. Kaynakta 36 AC vardır; önceki 35 sayısı tarihli analiz hatasıdır. İşveren onayı ve bağımsız insan kabulü beklemektedir.

> **Belge Türü:** Aşama 1 — Gereksinim Analizi ve Proje Kapsam Özeti  
> **Hazırlayan Ekip (Geliştirici ve QA):** Zeynep Bahar Evcil (2312721063), Dilara Bebek (2212721018)  
> **İşveren Ekibi (Client / Product Owner):** Eray Selçuk Erna, Tunahan Karabulut  
> **Ders / Ders Sorumlusu:** Yazılım Doğrulama ve Geçerleme (2026–2027 Güz) — Doç. Dr. Serap ERGÜN  
> **Kaynak Belgeler:**
> - `VV FinalProjesi Yonerge (4).pdf` (Ders Sorumlusu Final Yönergesi)
> - `Fakülte Çalışma Odası ve Akademisyen Randevu Sistem Gereksinimleri.docx` (**Sürüm v0.1**, 07.12.2026)  
> **Analiz Tarihi:** 08.12.2026  
> **Final Teslim Tarihi:** 12.12.2026 | **Sunum Tarihi:** 17.12.2026

---

## 1. Yönetici Özeti ve Proje Amacı

**Fakülte Çalışma Odası ve Akademisyen Randevu Sistemi**, fakültelerdeki çalışma odalarının kağıt liste veya kapıya ilk gelen esasına göre paylaşılmasından doğan çakışma/verimsizlik sorununu ve öğrencilerin akademisyen ofis saatlerini bilmeden kapıda beklemesi sorununu tek bir Türkçe web uygulamasında çözmek için tasarlanmıştır.

Bu proje, yalnızca çalışan bir web uygulaması üretmeyi değil; **ISO/IEC/IEEE 29148**, **ISO/IEC/IEEE 29119 (-2, -3, -4)**, **ISO/IEC 25010** ve **IEEE 1012** standartlarından uyarlanmış biçimde uçtan uca **Doğrulama (Verification)** ve **Geçerleme (Validation)** süreçlerini planlamayı, uygulamayı ve gerçek kanıtlarla raporlamayı zorunlu kılar.

> **Önemli Sürüm Notu:** İşveren ekibinden alınan gereksinim belgesi şu anda **v0.1** (ilk taslak, 07.12.2026) sürümündedir. İşveren ekibinin **Requirements Review** (Tablo 16 ve Tablo 17) süreci henüz tamamlanmamış ve **v1.0** sürümü onaylanmamıştır. Bu analiz belgesi v0.1 üzerinden hazırlanmıştır; geliştirici ekip adına sahte bir v1.0 veya sahte inceleme sonucu üretilmemiştir.

---

## 2. Yönerge Asgari Kapsam Karşılaştırması

İşveren belgesi (v0.1), ders yönergesinin Bölüm 1 asgari koşullarını fazlasıyla karşılamaktadır:

| Kapsam Ölçütü | Yönerge Asgari Koşulu | İşveren Belgesi (v0.1) | Durum |
| :--- | :--- | :--- | :--- |
| Fonksiyonel Gereksinimler (FR) | ≥ 8 | **17** (FR-01 – FR-17) | Karşılıyor |
| Fonksiyonel Olmayan Gereksinimler (NFR) | ≥ 4 | **6** (NFR-01 – NFR-06) | Karşılıyor |
| User Story (US) | ≥ 6 | **10** (US-01 – US-10) | Karşılıyor |
| Acceptance Criteria (AC) | Her US için pozitif + negatif | **35** (AC-01.1 – AC-10.4) | Karşılıyor |
| Use Case (UC) | ≥ 4 | **5** (UC-01 – UC-05) | Karşılıyor |
| Kullanıcı Rolleri | ≥ 2 | **3** (Öğrenci, Akademisyen, Yönetici) | Karşılıyor |
| Etkileşen Modüller | ≥ 3 | **4** (Kimlik Doğrulama, Oda Rezervasyonu, Akademisyen Randevusu, Yönetim) | Karşılıyor |
| Ölçülebilir İş Kuralları (BR) | ≥ 3 | **8** (BR-01 – BR-08) | Karşılıyor |
| Teknik Kapsam | Kalıcı veri, girdi doğrulama, hata/istisna yönetimi | PostgreSQL + Sunucu tarafı doğrulama + Özel hata sayfaları | Planlandı |

---

## 3. Kullanıcı Rolleri ve Kapsam Sınırları

### 3.1. Kullanıcı Rolleri

| Rol | Hesap Oluşturma | Yetki ve İşlemler |
| :--- | :--- | :--- |
| **Öğrenci** | Kendisi kayıt olur (`FR-01`, varsayılan uzantı `@ogr.universite.edu.tr`, ayar dosyasından değiştirilebilir) | Fakülte/oda seçimi, 14 zaman dilimini görüntüleme, bireysel/ekip rezervasyonu, rezervasyon iptali, akademisyen randevu talebi ve iptali, kendi geçmişini listeleme |
| **Akademisyen** | Yönetici tarafından oluşturulur (`FR-16`) | Ofis saati bloğu ekleme/düzenleme/silme (otomatik 20 dk dilimleme), gelen randevu taleplerini onaylama/reddetme |
| **Yönetici** | Kurulumda hazır gelir (seed/fixture) | Fakülte ve oda CRUD, oda kapatma/yeniden açma, akademisyen hesabı oluşturma, tüm hesapları pasifleştirme/aktifleştirme, rezervasyonları fakülte ve tarihe göre izleme |

### 3.2. Kapsam Dışı Özellikler (Tablo 2 — Kesinlikle Eklenmeyecektir)

İşveren belgesine sadık kalarak aşağıdaki özellikler proje kapsamı **dışında** bırakılacaktır:
1. E-posta doğrulama ve şifre sıfırlama (harici e-posta servisi gerektirir)
2. E-posta, SMS ve anlık bildirimler (durumlar uygulama içi listelerden izlenir)
3. Mobil uygulama (web uygulaması yeterlidir)
4. Üniversite bilgi sistemi (OBS/LDAP) entegrasyonu
5. Tekrarlayan haftalık rezervasyon (tek seferlik rezervasyon yeterlidir)

### 3.3. Başarı Ölçütleri (Tablo 4)

| ID | Hedef | Kabul Ölçütü | Doğrulama Yöntemi |
| :--- | :--- | :--- | :--- |
| **BG-01** | Çakışan rezervasyon olmaması | Testlerde aynı oda ve zaman dilimi için oluşan çift kayıt sayısı = **0** | Eş zamanlı entegrasyon testi + DB partial unique constraint + Locust |
| **BG-02** | Kolay rezervasyon | İlk kez kullanan 5 kişiden en az 4'ü ilk rezervasyonunu yardımsız ≤ 3 dakikada tamamlar | Kullanılabilirlik testi (5 katılımcı, 3 görev) |
| **BG-03** | Kuralların uygulanması | BR-01 – BR-08 kurallarına aykırı isteklerin %100'ü reddedilir | Birim + Entegrasyon + Sistem testleri |
| **BG-04** | Yanıt süresi | NFR-01 (20 eş zamanlı kullanıcı, 5 dk, ≥30 oda & ≥1000 rezervasyon altında %95 ≤ 2 sn) | Locust yük testi |

---

## 4. Fonksiyonel Gereksinimler Analizi (FR-01 – FR-17)

| ID | Özet Gereksinim | Öncelik | İlgili BR | Modül | Doğrulama Yöntemi (SRS) | Planlanan Test Seviyeleri ve Teknikler |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **FR-01** | Öğrenci kayıt (ad, soyad, okul e-postası, şifre: 8–20 krk, ≥1 harf & ≥1 rakam, benzersiz e-posta) | Yüksek | — | `accounts` | Test | Unit (EP, BVA: 7/8/20/21 krk), Integration, System (Playwright) |
| **FR-02** | E-posta ve şifre ile giriş/çıkış, rolüne uygun ana sayfaya yönlendirme | Yüksek | — | `accounts` | Test | Integration, System (Playwright) |
| **FR-03** | Art arda hatalı girişlerde hesabı geçici kilitleme (5 hata → 15 dk) | Orta | BR-08 | `accounts` | Test | Unit (BVA: 4/5/6 deneme, `freezegun` ile 14:59/15:00 dk), Integration |
| **FR-04** | Rol tabanlı ekran erişimi; pasif hesapla giriş engeli | Yüksek | — | `accounts` / `core` | Test | Integration (RBAC matrisi), System (Güvenlik) |
| **FR-05** | Fakülte seçimi ve odaların ad/kapasite ile listelenmesi | Yüksek | — | `rooms` | Test | Integration, System (Playwright) |
| **FR-06** | Seçili oda ve gün için 14 zaman diliminin (08:00–22:00) Müsait/Dolu/Kapalı gösterimi | Yüksek | BR-01, BR-03 | `rooms` | Test | Unit (saat/tarih sınırları), Integration, System |
| **FR-07** | Bireysel/ekip rezervasyon oluşturma (tür, kişi sayısı, başlangıç, 1–3 saat); rezervasyon no veya ret nedeni | Yüksek | BR-01–BR-04, BR-06 | `rooms` | Test | Unit (EP, BVA, Decision Table), Integration (eş zamanlılık), System |
| **FR-08** | Öğrencinin kendi rezervasyon ve randevularını durumlarıyla listelemesi | Orta | — | `rooms` / `appointments` | Test | Integration, System |
| **FR-09** | Öğrencinin kendi Aktif rezervasyonunu iptal etmesi (≥60 dk önce) | Yüksek | BR-05 | `rooms` | Test | Unit (BVA: 61/60/59 dk, State Transition), Integration, System |
| **FR-10** | Akademisyen ofis saati bloğu CRUD (08:00–18:00, 20 dk katı, ≤4 saat, çakışmasız, otomatik 20 dk dilimleme; blok silinince randevular İptal Edildi) | Yüksek | — | `appointments` | Test | Unit (EP, BVA: 20/25/240/260 dk, 08:00/18:00), Integration (cascade iptal), System |
| **FR-11** | Öğrencinin akademisyen seçip dilimleri görmesi, 10–200 krk konu ile randevu talebi | Yüksek | BR-07 | `appointments` | Test | Unit (BVA: 9/10/200/201 krk, BR-07), Integration (eş zamanlılık), System |
| **FR-12** | Akademisyenin bekleyen randevu taleplerini onaylaması veya reddetmesi (sahiplik kontrolü) | Yüksek | — | `appointments` | Test | Unit (State Transition), Integration (yetki kontrolü), System |
| **FR-13** | Öğrencinin bekleyen veya onaylı randevusunu iptal etmesi (≥60 dk önce) | Orta | BR-05 | `appointments` | Test | Unit (BVA: 61/60/59 dk, State Transition), Integration, System |
| **FR-14** | Yönetici fakülte ve oda CRUD (kapasite 1–12); odası olan fakülte ve Aktif rezervasyonu olan oda silinemez | Yüksek | — | `management` / `rooms` | Test | Unit (BVA: 0/1/12/13), Integration (silme kısıtları), System |
| **FR-15** | Yönetici oda kapatma ve yeniden açma; kapalı odaya rezervasyon engeli, ileri tarihli Aktif rezervasyonlar "Yönetici Tarafından İptal" | Yüksek | — | `management` / `rooms` | Test | Integration (toplu durum geçişi, yeniden açmada geri gelmeme), System |
| **FR-16** | Yönetici akademisyen hesabı oluşturma ve herhangi bir hesabı pasifleştirme/aktifleştirme | Orta | — | `management` / `accounts` | Test | Integration (benzersiz e-posta, pasif giriş engeli), System |
| **FR-17** | Yönetici tüm rezervasyonları fakülte ve tarihe göre filtreleyerek görüntüleme | Düşük | — | `management` | Gösterim | Integration (filtre sorguları), System (gösterim + kanıt) |

---

## 5. Fonksiyonel Olmayan Gereksinimler Analizi (NFR-01 – NFR-06)

| ID | Kalite Özelliği (ISO 25010) | Gereksinim Özeti | Öncelik | SRS Doğrulama | Planlanan Uygulama ve Test Yaklaşımı |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **NFR-01** | Performans Verimliliği | 20 eş zamanlı kullanıcı, 5 dk boyunca saat tablosu + rezervasyon isteği; %95 ≤ 2 sn; DB ≥ 30 oda ve ≥ 1.000 rezervasyon | Orta | Test | PostgreSQL indeksleme, `select_related`/`prefetch_related`, sentetik seed script (30+ oda, 1000+ rezervasyon), **Locust** 5 dk yük testi |
| **NFR-02** | Güvenlik | Şifreler düz metin değil, tek yönlü özet (hash) olarak saklanır | Yüksek | İnceleme | Django `PBKDF2PasswordHasher` (varsayılan) veya `Argon2`; DB incelemesi + birim test + Code Review + Bandit |
| **NFR-03** | Güvenlik | Oturumsuz erişim engeli, rol bazlı erişim kontrolü (RBAC), nesne düzeyinde sahiplik kontrolü (IDOR engeli) | Yüksek | Test | `@login_required`, `@role_required`, queryset/ownership kontrolleri, otomatik güvenlik entegrasyon ve sistem testleri |
| **NFR-04** | Kullanılabilirlik | İlk kez kullanan ≥5 kişiden ≥4'ü 3 görevin (rezervasyon, iptal, randevu talebi) her birini yardımsız ≤3 dk'da tamamlar | Orta | Test | Sade Bootstrap 5 arayüzü, 5 kişilik yapılandırılmış kullanılabilirlik testi (süre, hata sayısı, geri bildirim kaydı) |
| **NFR-05** | Güvenilirlik | Uygulama yeniden başlatıldığında kayıtlı veriler kaybolmaz | Yüksek | Test | Kalıcı PostgreSQL veritabanı; kayıt oluşturma → sunucu restart → doğrulama sistem testi |
| **NFR-06** | Kullanılabilirlik / Güvenlik | Geçersiz girdide ilgili alan yanında Türkçe ret nedeni; beklenmeyen hatalarda teknik ayrıntı (stack trace) gizlenir | Orta | Test | Form alan bazlı Türkçe hata mesajları, `DEBUG=False` ortamında özel 403/404/500 şablonları doğrulama testi |

---

## 6. İş Kuralları ve Test Tasarım Teknikleri Eşleştirmesi (BR-01 – BR-08)

| ID | Kural Özeti | Zorunlu Sınır Değerler | Uygulanacak Test Tasarım Teknikleri |
| :--- | :--- | :--- | :--- |
| **BR-01** | Bir odanın bir zaman diliminde en fazla 1 Aktif rezervasyon; eş zamanlı 2 istekten yalnızca 1'i kabul | Aynı dilime gelen 2. istek red | Decision Table, Eş Zamanlılık Entegrasyon Testi |
| **BR-02** | Ardışık 1–3 saatlik dilim, 22:00 sonrası bitemez | 0, 1, 3, 4 saat; 21:00 + 2 saat geçersiz | **EP**, **BVA**, **Decision Table** |
| **BR-03** | Bugün ile bugün + 7 gün arası; başlamış dilim seçilemez | Dün, bugün, bugün+7, bugün+8; saat 14:30'da 14:00 ve öncesi geçersiz | **EP**, **BVA** (`freezegun` ile deterministik) |
| **BR-04** | Ekip rezervasyonu: 2 ≤ kişi sayısı ≤ oda kapasitesi | Kapasite 6 oda için 1, 2, 6, 7 kişi | **EP**, **BVA**, **Decision Table** |
| **BR-05** | Rezervasyon/randevu iptali başlangıçtan ≥ 60 dk önce | 61 dk (geçerli), 60 dk (geçerli), 59 dk (geçersiz) | **BVA**, **State Transition** |
| **BR-06** | Öğrencinin aynı anda en fazla 2 Aktif rezervasyonu olabilir | 0, 1, 2 (kabul), 3. istek (red) | **BVA**, **Decision Table** |
| **BR-07** | Aynı akademisyenden aynı gün en fazla 1 bekleyen/onaylı randevu | 1. talep (kabul), 2. talep (red); reddedilen/iptal sonrası yeni talep (kabul) | **EP**, **Decision Table** |
| **BR-08** | Art arda 5 hatalı giriş → 15 dk kilit; başarılı giriş sayacı sıfırlar | 4, 5, 6 hatalı deneme; kilit süresinde doğru şifre red | **BVA**, **State Transition** |

---

## 7. Durum Geçişleri Özeti (Tablo 9)

### 7.1. Rezervasyon Durum Makinesi
- **Başlangıç:** `Aktif`
- `Aktif → İptal Edildi` (Öğrenci başlangıçtan ≥60 dk önce iptal ederse → dilimler `Müsait` olur)
- `Aktif → Yönetici Tarafından İptal` (Yönetici odayı kapatırsa → oda `Kapalı` olur; oda sonradan açılsa bile iptal edilen kayıtlar geri gelmez)
- `Aktif → Tamamlandı` (Bitiş saati geçtiğinde)
- **Son durumlar (Terminal):** `İptal Edildi`, `Yönetici Tarafından İptal`, `Tamamlandı` (bu durumlardan başka duruma geçiş yasaktır).

### 7.2. Akademisyen Randevusu Durum Makinesi
- **Başlangıç:** `Talep Edildi`
- `Talep Edildi → Onaylandı` (Akademisyen onaylarsa)
- `Talep Edildi → Reddedildi` (Akademisyen reddederse → dilim `Müsait` olur)
- `Talep Edildi → İptal Edildi` (Öğrenci ≥60 dk önce iptal ederse veya akademisyen bloğu silerse → dilim `Müsait` olur / blok silindiyse dilim kalkar)
- `Talep Edildi → Süresi Doldu` (Başlangıç saatine kadar yanıt verilmezse)
- `Onaylandı → İptal Edildi` (Öğrenci ≥60 dk önce iptal ederse veya akademisyen bloğu silerse)
- `Onaylandı → Tamamlandı` (Bitiş saati geçtiğinde)
- **Son durumlar (Terminal):** `Reddedildi`, `İptal Edildi`, `Süresi Doldu`, `Tamamlandı`.

---

## 8. Ekranlar ve Kullanıcı Akışları Planı (Tablo 15)

Arayüz, **açık renk ağırlıklı kurumsal tasarım** (Bootstrap 5, temiz kartlar, sade tipografi, gereksiz animasyon olmadan) ilkeleriyle 7 temel ekran etrafında planlanmıştır:

| Ekran ID | Ekran Adı | Rol | İlgili FR | Temel Akış ve Görsel İlkeler |
| :--- | :--- | :--- | :--- | :--- |
| **E-01** | Giriş ve Kayıt | Herkes | FR-01, FR-02, FR-03 | Sekmeli veya ayrı Giriş / Öğrenci Kayıt kartı; alan altı Türkçe doğrulama mesajları; kilitlenme uyarısı; rol bazlı yönlendirme |
| **E-02** | Fakülte ve Oda Seçimi | Öğrenci | FR-05 | Fakülte açılır listesi/kartları → seçilen fakültenin odaları (ad, kapasite, Açık/Kapalı rozeti) kart görünümünde |
| **E-03** | Saat Tablosu ve Rezervasyon Formu | Öğrenci | FR-06, FR-07 | Tarih seçici (Bugün .. Bugün+7) + 14 saatlik (08:00–21:00) renk ve etiket kodlu takvim (**Müsait:** yeşil, **Dolu:** kırmızı/gri, **Kapalı:** koyu gri, **Geçmiş:** pasif) + sağda/altta Bireysel/Ekip rezervasyon formu + başarıda rezervasyon numarası kartı |
| **E-04** | Rezervasyonlarım ve Randevularım | Öğrenci | FR-08, FR-09, FR-13 | İki sekme ("Oda Rezervasyonlarım", "Akademisyen Randevularım"); durum rozetleri; 60 dk kuralına uyan kayıtlarda onay modallı "İptal Et" butonu |
| **E-05** | Akademisyen Listesi ve Randevu Talebi | Öğrenci | FR-11 | Fakülte filtresi → Akademisyen seçimi → ileri tarihli 20 dk'lık randevu dilimleri (Müsait/Dolu) → 10–200 karakter konu alanı + canlı karakter sayacı |
| **E-06** | Akademisyen Paneli | Akademisyen | FR-10, FR-12 | İki bölüm: (1) Ofis Saati Blokları (ekle/düzenle/sil, otomatik 20 dk dilim önizleme, randevulu blok silme uyarısı), (2) Gelen Randevu Talepleri (Onayla / Reddet butonları + geçmiş filtre) |
| **E-07** | Yönetici Paneli | Yönetici | FR-14 – FR-17 | Sekmeli yönetim paneli: Fakülteler (CRUD), Odalar (CRUD + Aktif rezervasyon sayısını gösteren onaylı Kapat/Yeniden Aç), Kullanıcılar (Akademisyen ekle, tüm hesaplarda Pasifleştir/Aktifleştir), Rezervasyon İzleme (Fakülte + Tarih filtresi, sayfalanmış tablo) |

---

## 9. Değerlendirme Kriterleri ve Puan Ağırlıkları (Yönerge Bölüm 9)

Yönerge puan dağılımı, zaman ve eforun yalnızca kodlamaya değil **V&V kanıtlarına** yönlendirilmesi gerektiğini açıkça göstermektedir:

- **Gereksinim Süreçleri (`01_Requirements/`):** 23 puan (Vision & SRS: 10, US/AC/UC: 8, Requirements Review: 5) — *İşveren + teslim arşivi*
- **Test Planlama, Tasarım ve İzlenebilirlik (`02_Test_Planning/`):** 22 puan (STP & Risk: 7, Test Tasarımı & Test Cases: 10, RTM: 5)
- **Çalışan Yazılım ve Teknik Yapı (`03_Application/`):** 5 puan
- **Statik Doğrulama (`04_Static_Verification/`):** 10 puan (Statik analiz, kod kalitesi ve Code Review)
- **Dinamik Testler ve CI (`05_Dynamic_Testing/` + `.github/`):** 20 puan (Unit & Integration: 8, System & NFR: 7, Otomasyon & CI: 5)
- **Bağımsız Geçerleme, Hata Yönetimi ve Regresyon (`06_Validation/`, `07_Defect_Management/`):** 10 puan (UAT: 5, Defect & Regression: 5)
- **Final Değerlendirme ve Sunum (`08_Final_Assessment/`):** 10 puan (Kalite Metrikleri & V&V Özet: 5, Bireysel Katkı & Sunum: 5)

**Stratejik Çıkarım:** Çalışan yazılım tek başına 5 puandır; test tasarımı, statik doğrulama, dinamik testler, CI, UAT, hata yönetimi ve kalite raporlaması toplam **72 puan** değerindedir. Bu nedenle her kod modülü, baştan test edilebilir ve ölçülebilir kanıt üretecek şekilde geliştirilmelidir.
