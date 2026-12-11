"""Private local mail sink, available only during development."""
from base64 import b64encode
import os
from pathlib import Path
import subprocess

from django.conf import settings
from django.core.exceptions import ImproperlyConfigured
from django.core.mail.backends.filebased import EmailBackend as FileBackend


def protect_directory(directory):
    if os.name != "nt":
        directory.chmod(0o700)
        return
    command = (
        '$path = $env:CAMPUS_MAIL_ACL_PATH; '
        '$sid = [System.Security.Principal.WindowsIdentity]::GetCurrent().User.Value; '
        '$ErrorActionPreference = "Stop"; $acl = [System.IO.Directory]::GetAccessControl($path); '
        '$acl.SetSecurityDescriptorSddlForm("D:P(A;OICI;FA;;;$sid)", '
        '[System.Security.AccessControl.AccessControlSections]::Access); '
        '[System.IO.Directory]::SetAccessControl($path, $acl)'
    )
    try:
        subprocess.run(
            ["powershell.exe", "-NoProfile", "-NonInteractive", "-EncodedCommand",
             b64encode(command.encode("utf-16-le")).decode("ascii")],
            env={**os.environ, "CAMPUS_MAIL_ACL_PATH": str(directory.resolve())},
            check=True, capture_output=True, timeout=10,
        )
    except (subprocess.SubprocessError, OSError) as exc:
        raise OSError("Could not protect the Windows mail directory") from exc


class EmailBackend(FileBackend):
    def __init__(self, *args, **kwargs):
        if not settings.DEBUG:
            raise ImproperlyConfigured("Local mail sink requires DEBUG")
        directory = Path(settings.EMAIL_FILE_PATH)
        directory.mkdir(parents=True, exist_ok=True, mode=0o700)
        protect_directory(directory)
        super().__init__(*args, **kwargs)

    def open(self):
        result = super().open()
        if self.stream and os.name != "nt":
            os.chmod(self.stream.name, 0o600)
        return result

