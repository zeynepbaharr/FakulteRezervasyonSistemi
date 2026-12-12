> Güncel teslim notu: 12.12.2026 güncel durum: işverenlerin ortak nihai kararı Kabul. SRS v1.0, RR-01–RR-05 ve CR-03 onaylıdır. Bağımsız UAT 5 Pass / 0 Fail / 0 Blocked / 0 Not Run; yeniden değerlendirmede yeni bağımsız test yapılmadı. Gerçek Gmail teslimi, doğrulama ve öğrenci girişi teyit edildi; tekrar gönderim yapılmadı. PR #22 ve #23 main dalına birleştirildi. Main referansı cac06977943f95adf7e92ff0e5ab1191b9459ebc. Merge sonrası CI #54 başarılı (test, Chromium, Firefox). v1.1-teslim.2 bu main commit’ini gösterir. Bu belge düzeltmeleri ayrı PR ile sunulur; mevcut etiketler değişmez. Yeni nihai etiket ancak düzeltme PR’sinin merge işleminden sonra oluşturulabilir.
> Aşağıdaki önceki aşama ve inceleme kayıtları tarihseldir; eski bekleyen işlemler güncel yapılacaklar listesi değildir.

# Bağımsız kabul test paketi

Bu paket ders sorumlusunun eşleştirdiği grup içindir. Geliştirici yardımı almadan çalışın. Sonuç alanları boş bırakılmıştır; aşağıdaki senaryoların otomatik olarak geçmesi, bağımsız kabul yerine geçmez.

## Kurulum

Python 3.12+ ile ayrı sanal ortam oluşturun; `03_Application/requirements.txt` ve `requirements-dev.txt` yükleyin. macOS/Linux için proje kökünden:

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r 03_Application/requirements.txt -r 03_Application/requirements-dev.txt
export DJANGO_DEBUG=1
export SQLITE_PATH="$PWD/campus-demo-uat.sqlite3"
export STUDENT_EMAIL_DOMAIN=students.example.test
# Kendi seçeceğiniz en az 12 karakterli parolayı gizli girişle yazıp Enter'a basın.
read -r -s CAMPUS_DEMO_PASSWORD
export CAMPUS_DEMO_PASSWORD
python 03_Application/src/manage.py migrate
python 03_Application/src/manage.py seed_demo
python 03_Application/src/manage.py runserver 127.0.0.1:8000 --noreload
```

Windows'ta sanal ortamı `.venv\Scripts\Activate.ps1` ile etkinleştirin; aynı değişkenleri PowerShell `$env:...` üzerinden ayarlayın. `SQLITE_PATH`, kullanıcıya özel klasörde `campus-demo-uat.sqlite3` adlı yeni dosyanın tam yolu olmalıdır. Mevcut dosyaları silmeyin; eski demo yerine yeni adlı ayrı dosya seçin. Başlangıç adresi `http://127.0.0.1:8000/giris/`. Seed komutu yalnız ayrı demo veritabanında çalışır; gerçek kayıtları silmez. Ayrıntılar README ve DEMO_DATA.md içinde.

Hesaplar: öğrenci `elif@students.example.test`, akademisyen `deniz@example.test`, yönetici `ece@example.test`. Parola pakette bulunmaz; kurulumda sizin belirlediğiniz değerdir. Eski demo hesabında tekrarlı talepler varsa yeni ayrı demo dosyası kullanın. Demo öğrenci Elif için Deniz ile yarın mevcut bir talep bulunur; yeni randevu senaryosunda farklı akademisyen veya uygun başka gün seçin. Mevcut rezervasyonun saatini tekrarlamayın. Gelecek tarih ve kapasiteyi kontrol edin; 60 dakika kuralına uygun kayıt seçin.

## Beş kabul senaryosu

1. **UAT-01 / FR-07 / AC-04.1:** Verilen: kota hakkı olan öğrenci, müsait oda ve gelecek saat. Eğer: bireysel 1 saat rezervasyon yapılır. O zaman: numara ve Aktif durum görünür; saat tablosunda dilim doludur.
2. **UAT-02 / FR-09 / AC-05.1:** Verilen: aynı öğrencinin başlangıcına en az 60 dakika olan aktif rezervasyonu. Eğer: İptal et seçilip onaylanır. O zaman: İptal edildi görünür ve dilim yeniden müsait olur.
3. **UAT-03 / FR-11 / AC-07.1:** Verilen: akademisyenin gelecek ofis saati ve öğrencinin o akademisyende o güne ait bekleyen/onaylı talebi yok. Eğer: uygun dilim ve 10–200 karakter konu ile talep gönderilir. O zaman: Talep edildi görünür; dilim doludur.
4. **UAT-04 / FR-12 / AC-08.1:** Verilen: akademisyene gelen bekleyen talep. Eğer: akademisyen kendi Bekleyen talepler listesinden Onayla seçer. O zaman: Onaylandı durumu öğrenci ve akademisyen listelerinde görünür. Başka akademisyenin kaydı yönetilemez.
5. **UAT-05 / FR-15 / AC-09.3 / UC-05:** Verilen: gelecekte aktif rezervasyonu olan açık oda. Eğer: yönetici kapatma işlemini seçer, önizlemeyi okur ve onaylar. O zaman: oda kapanır, gelecekteki aktif rezervasyonlar Yönetici tarafından iptal olur; yeniden açmak iptalleri geri getirmez. Önce vazgeçildiğinde değişiklik olmamalıdır.

Her senaryo için ayrı kaydedin: tarih; değerlendirici grup; sürüm/SHA; ön koşul; gerçek gözlem; Pass/Fail/Blocked; geri bildirim; kanıt dosyası; Bug ID. Sonunda Kabul / Koşullu kabul / Ret ve gerekçesini, değerlendirici adını/onayını ekleyin. Geliştirici yanıtı ve karar kapanışı sonradan ayrı kaydedilir. PDF formu `UAT_Report.pdf` içindedir.

Ek CR-03 kontrolü: yeni öğrencinin ilk parolası ile link doğrulaması sonrası parola farklı olmalı; eski parola geçersiz, yeni parola geçerli olmalı. Yerel dosya posta kutusu gerçek posta teslimi sayılmaz. Gerçek SMTP yoksa bu sınırlılığı not edin. Başarı/kabul kararı uydurmayın.

## Gönderilecek kısa mesaj

“Merhaba, final projemizin bağımsız kabul testi için kurulum ve beş senaryoyu ekte paylaşıyoruz. Lütfen belirtilen sürümde, yönlendirmemiz olmadan uygulayıp gerçek sonuçları, geri bildirimleri ve kabul kararınızı forma kaydeder misiniz? Teknik sorun olursa senaryoyu Blocked işaretleyip ortamı not edebilirsiniz. Süreçte karşılaştığınız hataları silmeden paylaşmanızı rica ediyoruz.”

## Gönderilen sürüm ve sonraki değişiklik

Eray ve Tuna’ya gönderildiği kullanıcı tarafından bildirildi. Gerçek gönderim tarihi ve gönderilen ZIP manifest SHA’sı teyit bekler. Bu dosyanın yeni sürümü eski gönderilen paketi tanımlamaz. SMTP ayarı/mail metni güncellemesi CR-03 ekini etkiler; UAT-01–05 iş kuralları değişmedi. Kabul yeni sürüme taşınacaksa beş akış için kısa regresyon ve CR-03 tekrar kontrolü gerekir. Bağımsız sonuçlar henüz gelmedi.
