# Bağımsız kabul test paketi

Bu paket ders sorumlusunun eşleştirdiği grup içindir. Geliştirici yardımı almadan çalışın. Sonuç alanları boş bırakılmıştır; aşağıdaki senaryoların otomatik olarak geçmesi, bağımsız kabul yerine geçmez.

## Kurulum

Python 3.12+ ile ayrı sanal ortam oluşturun; `03_Application/requirements.txt` ve `requirements-dev.txt` yükleyin. `DJANGO_DEBUG=1`, `SQLITE_PATH=/private/tmp/campus-demo-uat.sqlite3`, `STUDENT_EMAIL_DOMAIN=students.example.test` ve kendi seçeceğiniz en az 12 karakterli `CAMPUS_DEMO_PASSWORD` ortam değişkenlerini ayarlayın. Windows'ta dosya yolunu kullanıcıya özel bir klasörde `campus-demo-uat.sqlite3` olarak seçin. `manage.py migrate`, `manage.py seed_demo`, `manage.py runserver 127.0.0.1:8000 --noreload` çalıştırın. Tam komut dosyası konumları README ve DEMO_DATA.md içindedir. Seed komutu yalnız ayrı demo veritabanında çalışır; gerçek kayıtları silmeyin.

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
