#!/usr/bin/env python3
"""Downloads every item image listed in docs/knowledge/sources/images.json.

Usage: python3 scripts/download_images.py [DEST_DIR] [--cookie "cf_clearance=..."] [--user-agent "..."]
DEST_DIR defaults to cyberpink/assets/images. Files that already exist are skipped.
"""
import argparse
import hashlib
import json
from pathlib import Path
from urllib.parse import quote
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "docs" / "knowledge" / "sources" / "images.json"
BASE = "https://static.wikia.nocookie.net/cyberpunk/images"
WIDTH = 720


def url_for(filename: str) -> str:
    digest = hashlib.md5(filename.encode()).hexdigest()
    return f"{BASE}/{digest[0]}/{digest[:2]}/{quote(filename)}/revision/latest/scale-to-width-down/{WIDTH}"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("dest", nargs="?", default=str(ROOT / "cyberpink" / "assets" / "images"))
    parser.add_argument("--cookie", default="", help="Cookie header copied from your browser (e.g. cf_clearance=...)")
    parser.add_argument("--user-agent", default="Mozilla/5.0", help="Use the same User-Agent as the browser the cookie came from")
    args = parser.parse_args()

    dest = Path(args.dest)
    dest.mkdir(parents=True, exist_ok=True)
    groups = json.loads(SOURCE.read_text(encoding="utf-8"))
    filenames = sorted({name for group in groups.values() for name in group.values()})

    failed = []
    for number, filename in enumerate(filenames, 1):
        target = dest / filename
        if target.exists():
            print(f"[{number}/{len(filenames)}] skip {filename}")
            continue
        headers = {"User-Agent": args.user_agent}
        if args.cookie:
            headers["Cookie"] = args.cookie
        try:
            with urlopen(Request(url_for(filename), headers=headers), timeout=30) as response:
                if response.headers.get_content_maintype() != "image":
                    raise OSError("response is not an image")
                target.write_bytes(response.read())
            print(f"[{number}/{len(filenames)}] ok   {filename}")
        except OSError as error:
            failed.append(filename)
            print(f"[{number}/{len(filenames)}] FAIL {filename}: {error}")

    print(f"\n{len(filenames) - len(failed)} ok, {len(failed)} failed")
    for filename in failed:
        print(f"  {filename}")


if __name__ == "__main__":
    main()
