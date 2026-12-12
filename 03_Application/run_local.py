"""Explicit local launcher: load the ignored private .env, without shell evaluation.

Usage: python 03_Application/run_local.py check
Production and CI continue to use src/manage.py and process environment directly.
"""
import os
import re
import runpy
import sys
from pathlib import Path


def load_local_env(path):
    if not path.is_file():
        raise ValueError('Yerel .env dosyası bulunamadı.')
    if os.name != 'nt' and path.stat().st_mode & 0o077:
        raise ValueError('Yerel .env dosyası izinlerini 600 olarak ayarlayın.')
    values = {}
    for number, line in enumerate(path.read_text(encoding='utf-8').splitlines(), 1):
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        key, sep, value = line.partition('=')
        key, value = key.strip(), value.strip()
        if not sep or not re.fullmatch(r'[A-Z][A-Z0-9_]*', key):
            raise ValueError(f'.env satır {number}: anahtar=değer biçimi gerekir.')
        if value.startswith(('"', "'")):
            if len(value) < 2 or value[-1] != value[0]:
                raise ValueError(f'.env satır {number}: kapanmayan tırnak.')
            value = value[1:-1]
        values[key] = value
    # Explicit local invocation makes this file authoritative, including DB isolation.
    for key in list(os.environ):
        if key.startswith('POSTGRES_'):
            os.environ.pop(key)
    os.environ.update(values)
    return values


if __name__ == '__main__':
    try:
        load_local_env(Path(__file__).resolve().parent.parent / '.env')
    except (ValueError, OSError):
        raise SystemExit('Yerel .env okunamadı. Dosyayı, biçimini ve erişim izinlerini kontrol edin.') from None
    src = Path(__file__).resolve().parent / 'src'
    sys.path.insert(0, str(src))
    sys.argv[0] = str(src / 'manage.py')
    runpy.run_path(str(src / 'manage.py'), run_name='__main__')
