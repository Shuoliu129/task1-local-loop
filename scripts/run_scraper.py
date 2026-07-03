#!/usr/bin/env python3
"""运行指定 scraper，将 stdout/stderr 写入 logs/<name>/latest.log。"""

import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRAPERS_DIR = ROOT / "scrapers"
LOGS_DIR = ROOT / "logs"


def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: run_scraper.py <scraper_name>", file=sys.stderr)
        print("Example: run_scraper.py quotes_toscrape", file=sys.stderr)
        return 1

    name = sys.argv[1].removesuffix(".py")
    scraper = SCRAPERS_DIR / f"{name}.py"
    if not scraper.is_file():
        print(f"ERROR: scraper not found: {scraper}", file=sys.stderr)
        return 1

    log_dir = LOGS_DIR / name
    log_dir.mkdir(parents=True, exist_ok=True)
    latest = log_dir / "latest.log"
    timestamped = log_dir / f"{datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')}.log"

    header = (
        f"=== run {name} @ {datetime.now(timezone.utc).isoformat()} ===\n"
        f"scraper={scraper}\n"
        f"cwd={ROOT}\n\n"
    )

    proc = subprocess.run(
        [sys.executable, str(scraper)],
        cwd=ROOT,
        capture_output=True,
        text=True,
    )

    body = (
        f"--- stdout ---\n{proc.stdout}\n"
        f"--- stderr ---\n{proc.stderr}\n"
        f"--- exit_code ---\n{proc.returncode}\n"
    )
    content = header + body

    for path in (latest, timestamped):
        path.write_text(content, encoding="utf-8")

    print(content, end="")
    print(f"[run_scraper] log written to {latest}")
    return proc.returncode


if __name__ == "__main__":
    raise SystemExit(main())
