"""Validate song Markdown entries and catalog/index.json for Proyecto Tarea Fina."""

from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

URL_RE = re.compile(r"https?://[^\s)>`]+")
REQUIRED_FIELDS = ("Artist:", "Song:", "Direct Link:")


def extract_urls(markdown_text: str) -> list[str]:
    """Return unique HTTP(S) URLs found in a Markdown song entry."""
    seen: set[str] = set()
    urls: list[str] = []
    for match in URL_RE.findall(markdown_text):
        cleaned = match.rstrip(".,;")
        if cleaned not in seen:
            seen.add(cleaned)
            urls.append(cleaned)
    return urls


def check_url_redirect(url: str, timeout: int = 12) -> dict:
    """Resolve HTTP redirects for a URL without downloading large payloads."""
    req = urllib.request.Request(url, headers={"User-Agent": "ProyectoTareaFina/1.0"}, method="HEAD")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return {"url": url, "final_url": resp.geturl(), "status": resp.status, "ok": 200 <= resp.status < 400}
    except urllib.error.HTTPError as exc:
        if exc.code == 405:
            get_req = urllib.request.Request(url, headers={"User-Agent": "ProyectoTareaFina/1.0"})
            with urllib.request.urlopen(get_req, timeout=timeout) as resp:
                return {"url": url, "final_url": resp.geturl(), "status": resp.status, "ok": 200 <= resp.status < 400}
        return {"url": url, "final_url": url, "status": exc.code, "ok": False}
    except Exception as exc:
        return {"url": url, "final_url": url, "status": 0, "ok": False, "error": str(exc)}


def validate_repo(root: Path, check_live: bool = False) -> list[str]:
    """Validate catalog/index.json and all songs/*.md entries. Returns list of errors."""
    errors: list[str] = []
    catalog_path = root / "catalog" / "index.json"
    if not catalog_path.exists():
        errors.append(f"Missing catalog file: {catalog_path}")
    else:
        try:
            data = json.loads(catalog_path.read_text(encoding="utf-8"))
            if not isinstance(data.get("songs"), list):
                errors.append("catalog/index.json must contain a 'songs' list")
        except json.JSONDecodeError as exc:
            errors.append(f"Invalid JSON in catalog/index.json: {exc}")

    songs_dir = root / "songs"
    if songs_dir.exists():
        for md_file in sorted(songs_dir.glob("*.md")):
            if md_file.name.lower() == "readme.md":
                continue
            content = md_file.read_text(encoding="utf-8")
            for field in REQUIRED_FIELDS:
                if field not in content:
                    errors.append(f"{md_file.name}: missing required field '{field}'")
            urls = extract_urls(content)
            if not urls:
                errors.append(f"{md_file.name}: no external song URL found")
            elif check_live:
                for url in urls:
                    res = check_url_redirect(url)
                    if not res["ok"]:
                        errors.append(f"{md_file.name}: link failed ({res['status']}) -> {url}")
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate Proyecto Tarea Fina song entries and links.")
    parser.add_argument("--root", default=".", help="Repository root path")
    parser.add_argument("--check-live", action="store_true", help="Verify external URLs over HTTP")
    args = parser.parse_args(argv)

    errors = validate_repo(Path(args.root), check_live=args.check_live)
    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1
    print("OK: catalog and song entries validated.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
