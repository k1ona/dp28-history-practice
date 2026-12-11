#!/usr/bin/env python3
"""Build the static site into site/ and write the offline pre-cache manifest (same as the Economics app).

Usage: python3 scripts/build.py
1. content-src/build_pages.py regenerates app/index.html and content/*.json from the content sources.
2. app/ and content/ are copied to site/, and every file is listed in precache-manifest.json so the
   service worker can cache the whole app for offline use. A new build gets a new version.
"""
import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
APP, CONTENT, SITE = ROOT / "app", ROOT / "content", ROOT / "site"


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    subprocess.run([sys.executable, str(ROOT / "content-src" / "build_pages.py"), str(ROOT)], check=True)
    if SITE.exists():
        shutil.rmtree(SITE)
    shutil.copytree(APP, SITE)
    shutil.copytree(CONTENT, SITE / "content")  # read by the Apps Script to build marking requests
    files = []
    for p in sorted(SITE.rglob("*")):
        if not p.is_file() or p.name in ("sw.js", "precache-manifest.json") or p.name.startswith("."):
            continue
        files.append({"path": p.relative_to(SITE).as_posix(), "bytes": p.stat().st_size, "sha256": sha(p)})
    version = hashlib.sha256("".join(f["sha256"] for f in files).encode()).hexdigest()[:12]
    (SITE / "precache-manifest.json").write_text(json.dumps({"version": version, "files": files}, indent=1) + "\n", encoding="utf-8")
    sw = (SITE / "sw.js").read_text(encoding="utf-8").replace("__VERSION__", version)
    (SITE / "sw.js").write_text(sw, encoding="utf-8")
    (SITE / ".nojekyll").write_text("", encoding="utf-8")
    total = sum(f["bytes"] for f in files)
    print(f"Built site/ · version {version} · {len(files)} files · {total / 1e6:.2f} MB")
    return 0


if __name__ == "__main__":
    sys.exit(main())
