# Ortak gereksinim inceleme kaydı

**12.12.2026 · Geliştirme sonrası.** Isveren A ([no gizli]) ve Isveren B ([no gizli]) ortak beyanla RR-01–05 önerilerini onayladı. Ayrı kişisel görüş veya görüşmenin biçimi bildirilmedi.

| Bulgu | Ortak karar | Gerekçe | Düzeltme durumu ve kanıtı |
|---|---|---|---|
| RR-01 | Kabul | CR-03'ü kapsam, FR/NFR/BR, hikâye, AC, UC ve ekran listesine bütünleştir. Şifre sıfırlama ve diğer kapsam dışı konuları koru. | Onaylı SRS §1–4 ve §5’te CR-03 bütünleştirildi. |
| RR-02 | Kabul | Hesap açılışı ve doğrulamayı ayır; GET görüntüleme, geçerli bağlantı ve CSRF korumalı POST, farklı kurallı yeni parola, önceki parolanın geçersizliği, kilit ve pasiflik değişmezliğini belirt. | FR-01/18, AC-01.1, AC-11.1/11.2/11.7 ve UC-06 güncellendi. |
| RR-03 | Kabul | FR-15, UC-05 ve AC-09.3'ü çapraz bağla. Önizleme iki gelecekteki kayıt gösterir, iptal durumu yalnız onaydan sonra değişir. Yeniden açma iptalleri geri getirmez. AC Pass ile ek UC doğrulamasını ayır. | FR-15 ve UC-05 çapraz eşlendi. Sayılı önizleme ve yeniden açma için manuel kanıt açık. |
| RR-04 | Kabul | Tarihsel kapakları tarihli olarak ayır. Güncel özet ve sürüm referansını düzelt; orijinal UAT sonucuna dokunma. | Onaylı belgelerde durum güncel. Geliştirici kapakları için uygulama teyidi yok. |
| RR-05 | Kabul | FR-18/AC-11.2/UC-06 için parola değişimi ve eski parola reddi kanıtlarını bağla. FR-15/UC-05 için sayılı önizleme ve yeniden açma testlerini ayrı göster. Tarihli işveren beyanını ekle. | SRS §5 eşlemeleri tamamlandı. Geliştirici XLSX/JSON RTM güncelleme teyidi yok. |

Ayrıntılı kaynak ve sorumlular [Requirements Review](Requirements_Review.pdf) içinde. Onaylanan sürüm [SRS v1.0](SRS_v1.0.pdf), SHA-256 `25a5ebe6247b07fada0c8e7743eaeae6c0650b71e95cd66efb5e621ffd7ae667`. Beyan kaynağı [Nihai kabul kaydı](Nihai_Kabul_Kaydi.md).
