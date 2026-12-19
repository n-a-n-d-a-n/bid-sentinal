"""Prepare an existing local demo database. Run from backend/."""
import asyncio
from pathlib import Path
import subprocess
import sys

BACKEND = Path(__file__).resolve().parents[1]


def prepare(settings, seed):
    if not settings.ENABLE_DEMO_MODE or settings.ENVIRONMENT.lower() in {"prod", "production"}:
        raise SystemExit("Demo seeding requires demo mode outside production.")
    print("Applying database migrations...", flush=True)
    subprocess.run([sys.executable, "-m", "alembic", "upgrade", "head"],
                   cwd=BACKEND, check=True)
    print("Seeding scenarios and policy examples...", flush=True)
    asyncio.run(seed())
    print("Seed scripts finished. Start the API and check /api/v1/system/readiness.")


if __name__ == "__main__":
    if Path.cwd().resolve() != BACKEND:
        raise SystemExit("Run python scripts/sih_bootstrap.py from backend/ to load backend/.env.")
    sys.path.insert(0, str(BACKEND))
    from app.core.config import settings
    from seed_demo_all import main as seed_all_scenarios

    prepare(settings, seed_all_scenarios)
