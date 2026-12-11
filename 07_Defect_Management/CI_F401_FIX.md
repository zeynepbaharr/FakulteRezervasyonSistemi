# CI hata kaydı — F401 / PR #3

10.12.2026 · Dal: `dilara/proje-iyilestirme` · Başarısız kaynak: `2910f0d471737d0ab7a417b8bc635dd2ebaa9b7d`.

## Hata ve etkisi

[PR #3](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/pull/3) için [Django doğrulama #14](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/actions/runs/48637593299) (`pull_request`) ve [#13](https://github.com/zeynepbaharr/FakulteRezervasyonSistemi/actions/runs/48636932210) (`push`) GitHub API kayıtları ve iş logları üzerinden doğrulandı. `test` işi Ruff adımında exit 1 ile durdu; dolayısıyla birim/entegrasyon/kapsam ve kapsam artifact yükleme adımları çalışmadı. Bu durum testlerin başarısız olduğu anlamına gelmez; bu iki koşuda test adımı atlanmıştır. Tarayıcı işleri bağımsızdır; sonuçları ham metadata içinde ayrı tutulur.

Neden: `03_Application/src/apps/appointments/test_ui_sections.py:4:46` içindeki `apps.rooms.models.Reservation` kullanılmıyor. Önceki sunum testinden kalan import Ruff `F401` kuralını ihlal ediyordu. Yerelde aynı komutla tek hata yeniden üretildi.

## Düzeltme

Yalnız kullanılmayan `Reservation` importu kaldırıldı. `Faculty`, `Room` ve kullanılan `reserve` servisi korundu. Uygulama işlevleri, testler, CI YAML, Ruff seçimleri ve kapsam eşikleri değiştirilmedi. Test silinmedi, `noqa`/ignore eklenmedi.

## Gerçek yerel doğrulama

[Ham kanıt klasörü](../05_Dynamic_Testing/Evidence/CI-F401/) ilk hata, düzeltilmiş çıktı, GitHub #13/#14 job/step metadatası, Ruff log kesitleri ve test kayıtlarını içerir.

- `python -m ruff check 03_Application/src --select E4,E7,E9,F`: **All checks passed!**
- `python 03_Application/src/manage.py makemigrations --check --dry-run`: **No changes detected**.
- CI ile aynı `coverage run --rcfile=../.coveragerc manage.py test apps.accounts apps.rooms apps.appointments --verbosity 2`: PostgreSQL üzerinde **193 test / 190 başarılı / 3 kapsam dışı atlandı**.
- `coverage json` ve `coverage html` üretildi; `python ../tests/verification/check_coverage.py coverage.json`: satır **1085/1142 = %95,01**, dal **216/258 = %83,72**. Mevcut ayrı %80/%70 eşikleri geçildi.
- `python 03_Application/src/manage.py test apps.appointments.browser_tests --verbosity 2`: Chromium **20/20**, Firefox **20/20 başarılı**.

Komutlar mevcut `.venv314/bin/python` ile yürütüldü. Yerel ortam macOS/Python 3.14/PostgreSQL 18; GitHub iş akışı Ubuntu/Python 3.12/PostgreSQL 16 kullanır. Yerel sonuçlar GitHub sonucu olarak sunulmaz. Tarayıcı yerel yürütülebilir konumu ortam değişkenleriyle sağlandı; senaryolar ve komut aynı kaldı. `performance.yml` yalnız `workflow_dispatch` ile çalışan bağımsız bir yük işidir; tek kullanılmayan import düzeltmesi için tetiklenmedi. İş akışının hiçbir kontrolü gevşetilmedi.

Teslimdeki eski hata/test kanıtları ve yerel veritabanı korunur. GitHub bağlantısının 404 erişim yanıtından sonra aynı repo için mevcut Git yetkisiyle salt okunur API kayıtları alındı. Kimlik bilgileri kanıtlara/commit'e yazılmadı. Main veya merge işlemi yapılmaz.
