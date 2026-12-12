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
| Bağımsız UAT | 5 Pass / 0 Fail / 0 Blocked / 0 Not Run. 12.12.2026 kararı Koşullu Kabul. Test edilen aday 881e8f3. |

[Final denetimi](FINAL_AUDIT_REPORT.md), [teslim takibi](FINAL_TESLIM_TAKIP.md), [katılımcı kaydı](06_Validation/DEGERLENDIRME_KAYDI.md) ve [UAT kaynak ve kapanış tablosu](06_Validation/UAT_GELISTIRICI_YANITI.md) güncel durumun kaynaklarıdır. Tarihsel dosyalar [denetim öncesi arşivde](08_Final_Assessment/Archive/pre-denetim-1ec36f0) saklanır.

## Sürümler ve lisanslar

[GitHub deposu](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi). Etiketli sürümler ve ana dalın son doğrulanmış paket SHA'sı [teslim takibinde](FINAL_TESLIM_TAKIP.md) yer alır. Bu denetimin PR SHA'sı ve CI sonucu GitHub PR sayfasında görünür.

Çalışma zamanı ve test bağımlılıklarının lisansları kendi dağıtım paketlerinde bulunur. Başlıca araçlar Django (BSD-3-Clause), PostgreSQL (PostgreSQL License), Playwright (Apache-2.0), Ruff (MIT), Coverage.py (Apache-2.0) ve Locust'tur (MIT).
