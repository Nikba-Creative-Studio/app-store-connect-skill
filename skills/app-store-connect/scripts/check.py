"""Offline checks for one iOS listing or screenshot slot."""
import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

LIMITS = dict(name=30, subtitle=30, promotional_text=170, description=4000,
              keywords=100, whats_new=4000, review_notes=4000)
URLS = {"support_url", "privacy_url", "marketing_url"}


def metadata(data):
    if not isinstance(data, dict):
        return ["expected a JSON object"]
    errors = []
    required = {"name", "description", "keywords", "support_url", "privacy_url"}
    if data.get("release") == "update":
        required.add("whats_new")
    elif data.get("release") == "first":
        if "whats_new" in data:
            errors.append("omit whats_new for first release")
    else:
        errors.append("release must be first or update")
    for key in sorted(required - data.keys()):
        errors.append(f"{key} missing")
    for key, value in data.items():
        if key == "release":
            continue
        if key not in LIMITS and key not in URLS:
            errors.append(f"unsupported key {key}")
        elif not isinstance(value, str) or not value.strip():
            errors.append(f"{key} needs nonempty text")
        elif key in URLS:
            url = urlsplit(value)
            if (url.scheme not in ("http", "https") or not url.hostname
                    or re.search(r"\s", value) or url.username is not None):
                errors.append(f"{key} needs a public HTTP(S) URL")
        else:
            binary = key in ("keywords", "review_notes")
            count = len(value.encode("utf-8")) if binary else len(value)
            print(f"{key}: {count}/{LIMITS[key]} {'bytes' if binary else 'characters'}")
            if count > LIMITS[key] or (key == "name" and len(value.strip()) < 2):
                errors.append(f"{key} outside length range")
            if key == "keywords":
                terms = value.split(",")
                if any(len(t.strip()) < 3 for t in terms):
                    errors.append("keyword shorter than three characters")
                if any(t != t.strip() for t in terms):
                    print("Suggestion: remove spaces around commas")
                if len({t.strip().casefold() for t in terms}) != len(terms):
                    print("Suggestion: remove duplicate keywords")
    return errors


def screens(folder, sizes):
    from PIL import Image
    formats = {".png": "PNG", ".jpg": "JPEG", ".jpeg": "JPEG"}
    files = sorted(p for p in folder.iterdir() if p.is_file() and not p.name.startswith("."))
    errors = []
    if not 1 <= len(files) <= 10:
        errors.append("expected 1–10 files in this slot")
    for path in files:
        fmt = formats.get(path.suffix.lower())
        if not fmt:
            errors.append(f"{path.name}: unsupported extension")
            continue
        try:
            with Image.open(path, formats=["PNG", "JPEG"]) as im:
                im.verify()
            with Image.open(path, formats=["PNG", "JPEG"]) as im:
                size = f"{im.width}x{im.height}"
                print(f"{path.name}: {im.format} {size} {im.mode}")
                if size not in sizes:
                    errors.append(f"{path.name}: unexpected dimensions")
                    continue
                im.load()
                if im.format != fmt or getattr(im, "is_animated", False):
                    errors.append(f"{path.name}: expected static {fmt}")
                if "A" in im.getbands() or "transparency" in im.info:
                    errors.append(f"{path.name}: alpha or transparency")
        except (OSError, ValueError, SyntaxError, Image.DecompressionBombError) as exc:
            errors.append(f"{path.name}: {exc}")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest="mode", required=True)
    modes.add_parser("metadata").add_argument("file", type=Path)
    images = modes.add_parser("screens")
    images.add_argument("folder", type=Path)
    images.add_argument("--size", action="append", required=True, metavar="WIDTHxHEIGHT")
    args = parser.parse_args()
    try:
        if args.mode == "metadata":
            errors = metadata(json.loads(args.file.read_text(encoding="utf-8")))
        else:
            errors = screens(args.folder, args.size)
    except ImportError:
        parser.error("install Pillow for screenshot checks")
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    for error in errors:
        print("ERROR:", error, file=sys.stderr)
    if not errors:
        print("Local checks passed. Verify content and coverage in App Store Connect.")
    return int(bool(errors))


if __name__ == "__main__":
    sys.exit(main())
