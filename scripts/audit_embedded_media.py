"""Inventory project-owned media and unresolved legacy storage references.

Run from any directory. No network or credentials required. Never substitutes
different artwork for an unavailable file. --write updates the checked manifest.
"""
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "scripts" / "embedded-media.json"
EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".svg", ".ico",
              ".mp4", ".webm", ".mp3", ".wav", ".ogg", ".woff", ".woff2",
              ".ttf", ".pdf", ".xlsx", ".glb"}


def inventory():
    embedded = []
    for folder in ("public", "src/assets"):
        for path in sorted((ROOT / folder).rglob("*")):
            if path.is_file() and path.suffix.lower() in EXTENSIONS:
                embedded.append({"path": path.relative_to(ROOT).as_posix(),
                                 "bytes": path.stat().st_size,
                                 "sha256": hashlib.sha256(path.read_bytes()).hexdigest()})
    unavailable = []
    source = [(p, p.read_text()) for p in (ROOT / "src").rglob("*")
              if p.suffix in {".tsx", ".ts", ".css"}]
    for folder in ("src", "scripts"):
        for path in sorted((ROOT / folder).rglob("*.asset.json")):
            data = json.loads(path.read_text())
            relative = path.relative_to(ROOT).as_posix()
            if path.with_name(path.name.removesuffix(".asset.json")).exists():
                continue
            refs = [p.relative_to(ROOT).as_posix() for p, text in source
                    if path.name in text or data.get("url", "missing-url") in text]
            unavailable.append({"pointer": relative, "filename": data.get("original_filename"),
                                "referenced_by": refs})
    return {"embedded": embedded, "unavailable_legacy_media": unavailable}


def verify_saved_files():
    saved = json.loads(MANIFEST.read_text())
    failures = []
    for item in saved["embedded"]:
        path = ROOT / item["path"]
        if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != item["sha256"]:
            failures.append(item["path"])
    if failures:
        raise SystemExit("Missing or changed embedded media: " + ", ".join(failures))
    return len(saved["embedded"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if args.write:
        data = inventory()
        MANIFEST.write_text(json.dumps(data, indent=2) + "\n")
        print(f"Embedded: {len(data['embedded'])}; unavailable legacy files: {len(data['unavailable_legacy_media'])}")
    else:
        print(f"Verified {verify_saved_files()} embedded files. See manifest for unresolved legacy media.")