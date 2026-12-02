#!/usr/bin/env python3
"""Turn a 7z asset kit into a documented entry under kits/<slug>/.

    python tools/ingest.py <archive-or-part1> --slug <slug> --name "Kit Name" \
        --source <url> --licence CC0-1.0 --author "Author Name" [--tags a,b] \
        [--licence-url <url>] [--notes "..."]

What it does:
  1. finds every part of a multi-volume .7z.001/.002/... set and checks they are
     all present before touching anything;
  2. extracts into kits/<slug>/files/ (refuses to overwrite an existing kit);
  3. finds the licence file inside the archive and copies it to kits/<slug>/LICENSE
     untouched — the original licence always travels with the files;
  4. writes ASSET.md (metadata) and manifest.json (every file + sha256);
  5. rebuilds CATALOG.md and the by-type index.

Nothing is committed. Review the tree, then commit.
"""

import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

LICENCE_NAMES = re.compile(
    r"^(licen[cs]e|copying|notice|readme[-_]?licen[cs]e|licen[cs]e[-_]\w+)"
    r"(\.(txt|md|markdown|html|pdf|rtf))?$", re.I)
LICENCE_HINTS = re.compile(r"cc0|creative ?commons|public domain|mit licence|"
                           r"licen[cs]e|attribution|opolyform", re.I)


def die(msg):
    print(f"error: {msg}", file=sys.stderr)
    sys.exit(1)


def sha256_of(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def collect_parts(path: Path):
    """Return the full ordered list of volumes for a split archive."""
    name = path.name
    m = re.match(r"^(.*)\.7z\.(\d{3,})$", name)
    if not m:
        if not name.lower().endswith(".7z"):
            die(f"{name} is not a .7z or .7z.001 file")
        return [path]
    stem = m.group(1)
    folder = path.parent
    parts = sorted(p for p in folder.iterdir()
                   if re.match(rf"^{re.escape(stem)}\.7z\.\d{{3,}}$", p.name))
    nums = [int(p.name.rsplit(".", 1)[1]) for p in parts]
    if nums != list(range(nums[0], nums[0] + len(nums))):
        die(f"volume numbers are not contiguous: {nums}")
    return parts


def extract(parts, dest: Path):
    try:
        import py7zr
    except ImportError:
        die("py7zr is not installed — run: pip install py7zr")
    first = parts[0]
    with py7zr.SevenZipFile(first, mode="r") as z:
        names = z.getnames()
        z.extractall(path=dest)
    return names


def find_licence(root: Path):
    """Best licence candidate: shallowest file whose name looks like a licence."""
    cands = []
    for dirpath, dirnames, filenames in os.walk(root):
        depth = len(Path(dirpath).relative_to(root).parts)
        for fn in filenames:
            if LICENCE_NAMES.match(fn):
                cands.append((depth, fn.lower(), Path(dirpath) / fn))
    if not cands:
        return None
    cands.sort()
    # prefer an explicit LICENCE/COPYING over a README
    for depth, fn, p in cands:
        if fn.startswith(("licen", "copying")):
            return p
    return cands[0][2]


def detect_licence_text(text: str):
    t = text[:20000]
    if re.search(r"CC0 1\.0|CC0-1\.0|Creative Commons Zero", t, re.I):
        return "CC0-1.0"
    m = re.search(r"CC[- ]BY[- ]SA[- ](\d\.\d)", t, re.I)
    if m:
        return f"CC-BY-SA-{m.group(1)}"
    m = re.search(r"CC[- ]BY[- ](\d\.\d)", t, re.I)
    if m:
        return f"CC-BY-{m.group(1)}"
    if re.search(r"\bMIT License\b|Permission is hereby granted, free of charge", t, re.I):
        return "MIT"
    if re.search(r"Apache License", t, re.I):
        return "Apache-2.0"
    if re.search(r"GNU GENERAL PUBLIC LICENSE", t, re.I):
        return "GPL"
    return ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("archive")
    ap.add_argument("--slug", required=True)
    ap.add_argument("--name", required=True)
    ap.add_argument("--source", default="")
    ap.add_argument("--licence", default="")
    ap.add_argument("--licence-url", default="")
    ap.add_argument("--author", default="")
    ap.add_argument("--version", default="")
    ap.add_argument("--tags", default="")
    ap.add_argument("--notes", default="")
    a = ap.parse_args()

    archive = Path(a.archive).expanduser().resolve()
    if not archive.exists():
        die(f"{archive} not found")
    slug = re.sub(r"[^a-z0-9-]+", "-", a.slug.lower()).strip("-")
    target = ROOT / "kits" / slug
    if target.exists():
        die(f"kits/{slug} already exists — remove it or pick another slug")

    parts = collect_parts(archive)
    print(f"volumes: {len(parts)} · {sum(p.stat().st_size for p in parts)/1e6:.1f} MB")

    files_dir = target / "files"
    files_dir.mkdir(parents=True)
    tmp = Path(tempfile.mkdtemp(prefix="ingest-"))
    try:
        names = extract(parts, tmp)
        # collapse a single wrapper directory so kits/<slug>/files/ is the root
        entries = list(tmp.iterdir())
        src_root = entries[0] if len(entries) == 1 and entries[0].is_dir() else tmp
        for item in src_root.iterdir():
            shutil.move(str(item), str(files_dir / item.name))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    # licence
    lic = find_licence(files_dir)
    licence = a.licence
    if lic:
        shutil.copy2(lic, target / "LICENSE")
        if not licence:
            try:
                licence = detect_licence_text(lic.read_text(errors="ignore"))
            except Exception:
                licence = ""
    if not licence:
        licence = "UNKNOWN — check the kit's own readme"

    # manifest
    files = []
    for dirpath, dirnames, filenames in os.walk(files_dir):
        for fn in sorted(filenames):
            p = Path(dirpath) / fn
            files.append({"path": p.relative_to(files_dir).as_posix(),
                          "bytes": p.stat().st_size,
                          "sha256": sha256_of(p)})
    manifest = {
        "slug": slug,
        "archive": {"file": archive.name, "volumes": [p.name for p in parts],
                    "bytes": sum(p.stat().st_size for p in parts),
                    "sha256": sha256_of(parts[0])},
        "file_count": len(files),
        "total_bytes": sum(f["bytes"] for f in files),
        "files": files,
    }
    (target / "manifest.json").write_text(json.dumps(manifest, indent=1), encoding="utf-8")

    tags = [t.strip() for t in a.tags.split(",") if t.strip()]
    fm = ["---",
          f"name: {a.name}",
          f"slug: {slug}",
          f"kind: kit",
          f"licence: {licence}",
          f"licence_url: {a.licence_url}",
          f"licence_file: {'LICENSE' if lic else ''}",
          f"source: {a.source}",
          f"author: {a.author}",
          f"version: {a.version}",
          f"added: {__import__('datetime').date.today().isoformat()}",
          f"tags: [{', '.join(tags)}]",
          f"files: {len(files)}",
          f"bytes: {manifest['total_bytes']}",
          "---", "",
          f"# {a.name}", ""]
    if a.notes:
        fm += [a.notes, ""]
    fm += ["## Licence", "",
           f"**{licence}**" + (f" — <{a.licence_url}>" if a.licence_url else ""), "",
           "The kit's own licence file is kept verbatim as [`LICENSE`](LICENSE). "
           "Nothing in this repository relicenses it. If you redistribute these "
           "files, keep that file with them.", "",
           "## Contents", "",
           f"{len(files):,} files · {manifest['total_bytes']/1e6:.1f} MB · "
           f"extracted from `{archive.name}`" +
           (f" ({len(parts)} volumes)" if len(parts) > 1 else ""), "",
           "See [`manifest.json`](manifest.json) for every file with its size and SHA-256.", "",
           "## Source", "",
           (f"- Origin: <{a.source}>" if a.source else "- Origin: not recorded"),
           (f"- Author: {a.author}" if a.author else ""), ""]
    (target / "ASSET.md").write_text("\n".join([x for x in fm if x is not None]), encoding="utf-8")

    print(f"ingested kits/{slug}: {len(files)} files, licence {licence}")
    subprocess.run([sys.executable, str(ROOT / "tools" / "build_catalog.py")], check=True)


if __name__ == "__main__":
    main()
