"""Repeatable, equal-scope analysis of application code, excluding tests/migrations."""
import argparse
import subprocess
import sys
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("source", type=Path)
parser.add_argument("output", type=Path)
parser.add_argument("--label", default="after")
args = parser.parse_args()
args.output.mkdir(parents=True, exist_ok=True)
files = [str(p) for p in sorted((args.source / "apps").rglob("*.py"))
         if "migrations" not in p.parts and not p.name.startswith("test_") and p.name not in {"tests.py", "browser_tests.py"}]
command = [sys.executable, "-m", "bandit", *files, "-f", "json", "-o", str(args.output / f"bandit-production-{args.label}.json")]
result = subprocess.run(command, check=False)
raise SystemExit(result.returncode)
