"""Offline checks for the demo setup sequence."""
from subprocess import CalledProcessError
from types import SimpleNamespace
from unittest import TestCase
from unittest.mock import AsyncMock, patch

from scripts import sih_bootstrap as demo


@patch.object(demo.subprocess, "run")
class BootstrapTests(TestCase):
    def setUp(self):
        self.settings = SimpleNamespace(ENABLE_DEMO_MODE=True, ENVIRONMENT="development")
        self.seed = AsyncMock()

    def test_refuses_disabled_demo_or_production(self, run):
        for enabled, env in [(False, "development"), (True, "production"), (True, "PROD")]:
            self.settings.ENABLE_DEMO_MODE = enabled
            self.settings.ENVIRONMENT = env
            with self.assertRaises(SystemExit):
                demo.prepare(self.settings, self.seed)
        run.assert_not_called()
        self.seed.assert_not_called()

    def test_migration_failure_stops_seeding(self, run):
        run.side_effect = CalledProcessError(1, "alembic")
        with self.assertRaises(CalledProcessError):
            demo.prepare(self.settings, self.seed)
        self.seed.assert_not_called()

    def test_migrate_then_seed(self, run):
        run.side_effect = lambda *args, **kwargs: self.seed.assert_not_called()
        demo.prepare(self.settings, self.seed)
        run.assert_called_once_with(
            [demo.sys.executable, "-m", "alembic", "upgrade", "head"],
            cwd=demo.BACKEND, check=True,
        )
        self.seed.assert_awaited_once_with()
