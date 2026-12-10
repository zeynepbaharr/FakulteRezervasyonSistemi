"""Private local mail sink; never enabled in production or written to application logs."""
import os
from pathlib import Path
from django.conf import settings
from django.core.exceptions import ImproperlyConfigured
from django.core.mail.backends.filebased import EmailBackend as FileBackend


class EmailBackend(FileBackend):
    def __init__(self, *args, **kwargs):
        if not settings.DEBUG:
            raise ImproperlyConfigured("Local mail sink requires DEBUG")
        directory = Path(settings.EMAIL_FILE_PATH)
        directory.mkdir(parents=True, exist_ok=True, mode=0o700)
        directory.chmod(0o700)
        super().__init__(*args, **kwargs)

    def open(self):
        result = super().open()
        if self.stream:
            os.chmod(self.stream.name, 0o600)
        return result
