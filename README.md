[Final proje raporu (PDF)](Final_Proje_Raporu.pdf) · [ER ve UML diyagramları](08_Final_Assessment/Diyagramlar)

# Nihai kabul ve teslim

Nihai teslim adayı — 12.12.2026

İki işverenin 12.12.2026 ortak nihai kararı KABUL. SRS v1.0, RR-01–RR-05, CR-03 kapsamı ve KK-01–KK-09 yeniden değerlendirmesi onaylandı. Bu kayıt ortak beyana dayanır; imzalı belge değildir. Ayrı bireysel görüşler boş bırakıldı, geriye tarihli kayıt üretilmedi. Özgün ZIP ve 11 hash doğrulanan dosya özel arşivde değişmeden saklanır. GitHub kopyaları öğrenci numaraları/tam adlar çıkarılarak anonimleştirildi; kaynak ve kopya hashleri ayrıdır.

Önceki Koşullu Kabul tarihsel karardır. Bağımsız UAT 881e8f3 üzerinde 5 Pass, 0 Fail, 0 Blocked, 0 Not Run olarak korunur. Yeniden değerlendirmede yeni bağımsız test yapılmadı. UAT-05 destekli keşif, manuel önizleme sayısı ve yeniden açma eksikleri; UAT-02 zaman damgası ve UAT-03 talep öncesi görsel eksikleri kabulü engellemeyen takiplerdir. Yeni bağımsız SMTP/HTTPS, yük veya yeniden başlatma testi iddiası yoktur.

PR #22 ve #23 main dalına birleştirildi. Main referansı cac06977943f95adf7e92ff0e5ab1191b9459ebc. Merge sonrası CI #54 başarılı (test, Chromium, Firefox). v1.1-teslim.2 bu main commit’ini gösterir. Bu belge düzeltmeleri ayrı PR ile sunulur; mevcut etiketler değişmez. Yeni nihai etiket ancak düzeltme PR’sinin merge işleminden sonra oluşturulabilir. Uygulama ağacı 48d6b70de2189302948b318a79f87be2609d11b1 değişmedi. Onaylı SRS kimlikleri korunur. FR-18/AC-11.2/UC-06 yeni parola ve eski parola reddine; FR-15/UC-05 sayılı önizleme ve geri getirmeyen yeniden açmaya ayrıca eşlendi. AC-09.3 Pass ile bağımsız önizleme/yeniden açma yürütmesi aynı iddia değildir. RR-04 belge kapakları ve RR-05 geliştirici RTM eşitlemesi bu adayda tamamlandı; işverenin özgün geçmiş beyanı değiştirilmedi.

Gerekli teknik kontrol: kayıt/doğrulama ve oda yönetimi 27 hedefli SQLite regresyonu Pass (13,430 sn), SMTP yeniden gönderilmedi. Önceki tam ölçümler PostgreSQL 197 Pass/3 Skip, SQLite 184 Pass/16 Skip; 21 Unit/176 Integration; aynı 20 System senaryosu Chromium ve Firefox'ta 20'şer Pass. Bu sayılara 27 tekrar eklenmez. Satır 1133/1190=%95,21; dal 229/272=%84,19; ayrı AST deyim 1060/1111=%95,41. Kaynak kod değişmedi; main CI #54 başarılı: https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/actions/runs/48996964499. 26/26 güncel aday doğrulaması ve Windows 3 Pass/1 POSIX Skip önceki PR #22 kanıtı olarak korunur.

Gereksinim yürütme kapsamı özgün FR/NFR 23/23, CR-03 dahil 26/26. Geniş RTM 112/112 kanıt eşli; 110 teknik, 2 insan kaydı. Teste eşleme, yürütme ve Pass ayrı alanlardır; işveren Kabul kararı tek başına yeni test Pass üretmez. NFR-04 13e8b08 serisi 17,2/8,6/28,4 sn ortalamalar ve her görevde 5/5; görev hata adedi ölçülmedi. Eski seri ile birleştirilmedi. Ürün hata envanteri 13, CI kaydı 2; toplam 15/15 kapalı. Yoğunluk 13/1,473 = 8,83 hata/KLOC tarihli 1ec36f0 seçimine aittir.

Ekip içi tahmin 92/100; öğretim üyesi notu değildir. Belgelenen onaylar puana işlendi; geliştirme öncesi review/STP kronolojisi, boş bireysel görüşler, destekli UAT kapsamı ve henüz yapılmamış 17.12.2026 sunumu nedeniyle 100 verilmedi. Nihai kabul, teknik izlemelerin hepsinin yeniden test edildiği anlamına gelmez.

Mevcut v1.0=61ced3e257be59730860a3e1f221ae539ab5f9f8 ve v1.1=5927b26255672430cc3d2ff31dde4cd5c0c3e5b8 tarihsel referansları değiştirilmez. Nihai aday SHA bu belgelere ait commit ve ZIP manifestindedir. v1.1 tarihsel sürümdür; v1.1-teslim.2=cac06977943f95adf7e92ff0e5ab1191b9459ebc. Etiketler taşınmadı. Bu belge düzeltmeleri için yeni etiket ancak son merge sonrasında verilir. Repo kimlik bilgisi olmadan erişilebilir; hocanın bizzat açtığı doğrulanamaz.

Özgün UAT ZIP/PDF/ham görüntüler ile işveren ZIP'inin dış Isveren_Paket_Inceleme bağlantıları bu onay arşivinde yoktur. GitHub'da anonim özet ve hashler vardır; bu dış özgün dosyaların hepsinin tekrar görüldüğü iddia edilmez. DOCX özgünleri kişisel bilgiler nedeniyle yalnız özel arşivdedir. Bu adayda yeni özellik, arayüz, migration veya bağımsız onay üretilmedi.

## Önceki kurulum ve tarihli kayıtlar

# Fakülte Çalışma Odası ve Akademisyen Randevu Sistemi

Django tabanlı uygulamada öğrenciler oda rezervasyonu ve akademisyen randevu talebi oluşturur. Akademisyenler ofis saatlerini ve talepleri yönetir. Yöneticiler oda ve hesap kayıtlarını yönetir.

## Kurulum ve çalıştırma

Python 3.12 veya üzeri kullanın. Yerel demo SQLite ile, doğrulama CI'ı PostgreSQL 16 ile çalışır. Üretim yapılandırmasını [ortam değişkeni örneğinden](03_Application/.env.example) oluşturun. Django 5.2, PostgreSQL sürücüsü ve test araçlarının paket sınırları [uygulama bağımlılıklarında](03_Application/requirements.txt) ve [test bağımlılıklarında](03_Application/requirements-dev.txt) kayıtlıdır.

```bash
python -m venv .venv
python -m pip install -r 03_Application/requirements.txt -r 03_Application/requirements-dev.txt
python 03_Application/src/manage.py migrate
python 03_Application/src/manage.py runserver 127.0.0.1:8000
```

Kurulum komutlarından önce sanal ortamı etkinleştirin. Windows PowerShell için `.venv/Scripts/Activate.ps1`, macOS/Linux için `source .venv/bin/activate` kullanın. Yerel ayarları ve sentetik üç rolü [demo veri kılavuzuna](DEMO_DATA.md) göre ayrı bir SQLite veritabanında hazırlayın. Öğrenci, akademisyen ve yönetici test hesaplarının parolasını ortamda belirleyin.

```bash
python 03_Application/src/manage.py test apps.accounts apps.rooms apps.appointments
python -m playwright install chromium firefox
python 03_Application/src/manage.py test apps.appointments.browser_tests
python -m ruff check 03_Application/src --select E4,E7,E9,F
```

PostgreSQL'e özgü eş zamanlılık testleri için örnek ayarları ve [CI yapılandırmasını](.github/workflows/ci.yml) kullanın. Gerçek SMTP için sunucu, port, kimlik ve parola ortamda tutulur. Üretimde 587 STARTTLS veya 465 SSL seçeneklerinden yalnızca birini etkinleştirin. Yerel posta simülasyonu için [e-posta doğrulama raporuna](EMAIL_VERIFICATION_REPORT.md) bakın.

## Teslim kanıtları

| Ölçüm | Son doğrulanmış sonuç |
|---|---|
| PostgreSQL / SQLite | 197 geçti, 3 atlandı / 184 geçti, 16 atlandı |
| Sistem tarayıcıları | Chromium 20/20, Firefox 20/20 |
| Kapsam | Satır 1133/1190 (%95,21), dal 229/272 (%84,19), ayrı AST deyim 1060/1111 (%95,41) |
| NFR-04 ve BG-02 | İlk kullanım bildiriminde görev başına 5/5, yardımsız ve ≤180 saniye. Hata sayıları ölçülmedi. |
| Gerçek SMTP | Gmail teslimi, doğrulama ve giriş kullanıcı teyidiyle başarılı. |
| Bağımsız UAT | 5 Pass / 0 Fail / 0 Blocked / 0 Not Run. İlk karar Koşullu Kabul; 12.12.2026 nihai karar Kabul. Test edilen aday 881e8f3. |

[Final denetimi](FINAL_AUDIT_REPORT.md), [teslim takibi](FINAL_TESLIM_TAKIP.md), [katılımcı kaydı](06_Validation/DEGERLENDIRME_KAYDI.md) ve [UAT kaynak ve kapanış tablosu](06_Validation/UAT_GELISTIRICI_YANITI.md) güncel durumun kaynaklarıdır. Tarihsel dosyalar [denetim öncesi arşivde](08_Final_Assessment/Archive/pre-denetim-1ec36f0) saklanır.

## Sürümler ve lisanslar

[GitHub deposu](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi). Etiketli sürümler ve ana dalın son doğrulanmış paket SHA'sı [teslim takibinde](FINAL_TESLIM_TAKIP.md) yer alır. Bu denetimin PR SHA'sı ve CI sonucu GitHub PR sayfasında görünür.

Çalışma zamanı ve test bağımlılıklarının lisansları kendi dağıtım paketlerinde bulunur. Başlıca araçlar Django (BSD-3-Clause), PostgreSQL (PostgreSQL License), Playwright (Apache-2.0), Ruff (MIT), Coverage.py (Apache-2.0) ve Locust'tur (MIT).
