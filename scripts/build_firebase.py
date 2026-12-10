"""
Prepare the frontend for Firebase Hosting.

Usage:
    python scripts/build_firebase.py https://your-app.vercel.app
    firebase deploy --only hosting

The static frontend is served by Firebase, while chat requests go to the
FastAPI backend deployed on Vercel (set ALLOWED_ORIGINS on Vercel).
"""
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "firebase-public"


def main() -> None:
    if len(sys.argv) != 2 or not sys.argv[1].startswith("http"):
        sys.exit("Usage: python scripts/build_firebase.py https://your-app.vercel.app")
    api_base = sys.argv[1].rstrip("/")

    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    shutil.copytree(ROOT / "static", OUT / "static")

    html = (ROOT / "templates" / "index.html").read_text(encoding="utf-8")
    html = html.replace("<!--API_BASE-->", f'<script>window.API_BASE="{api_base}";</script>')
    (OUT / "index.html").write_text(html, encoding="utf-8")
    print(f"Built {OUT} (API: {api_base})")


if __name__ == "__main__":
    main()
