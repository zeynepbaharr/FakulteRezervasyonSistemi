"""Configuration helper tests; fake values only, no network."""
import importlib.util
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

spec = importlib.util.spec_from_file_location('local_launcher', Path(__file__).resolve().parents[2] / 'run_local.py')
launcher = importlib.util.module_from_spec(spec)
spec.loader.exec_module(launcher)


class LocalEnvTests(unittest.TestCase):
    def env_file(self, folder, text):
        path = Path(folder) / '.env'
        path.write_text(text)
        path.chmod(0o600)
        return path

    def test_local_database_overrides_external_postgres_without_expansion(self):
        with tempfile.TemporaryDirectory() as folder, patch.dict(os.environ, {'POSTGRES_DB': 'external'}):
            p = self.env_file(folder, 'SQLITE_PATH=/tmp/local-only.sqlite3\nEMAIL_HOST_PASSWORD="$(never-run)"\n')
            values = launcher.load_local_env(p)
            self.assertEqual(values['EMAIL_HOST_PASSWORD'], '$(never-run)')
            self.assertNotIn('POSTGRES_DB', os.environ)
            self.assertEqual(os.environ['SQLITE_PATH'], '/tmp/local-only.sqlite3')

    def test_invalid_lines_do_not_change_environment_or_echo_secrets(self):
        with tempfile.TemporaryDirectory() as folder, patch.dict(os.environ, {'EMAIL_HOST': 'old'}):
            p = self.env_file(folder, 'EMAIL_HOST=new\nSECRET=\'private-fixture\n')
            with self.assertRaises(ValueError) as error:
                launcher.load_local_env(p)
            self.assertEqual(os.environ['EMAIL_HOST'], 'old')
            self.assertNotIn('private-fixture', str(error.exception))

    @unittest.skipIf(os.name == 'nt', 'POSIX file mode control')
    def test_shared_file_is_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            p = self.env_file(folder, 'EMAIL_HOST=example.test')
            p.chmod(0o644)
            with self.assertRaises(ValueError):
                launcher.load_local_env(p)

    def test_missing_file_is_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            with self.assertRaises(ValueError):
                launcher.load_local_env(Path(folder) / '.env')


if __name__ == '__main__':
    unittest.main()
