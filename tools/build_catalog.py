#!/usr/bin/env python3
"""Regenerate CATALOG.md, catalog.json and the by-type index.

Every asset folder (kits/<slug>/ or own/<slug>/) carries an ASSET.md whose
YAML-ish front matter is the single source of truth for that entry. Run this
after adding, removing or editing anything.

    python tools/build_catalog.py
"""

import hashlib
import json
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COLLECTIONS = [("kits", ROOT / "kits"), ("own", ROOT / "own")]

# Files that are metadata, not assets.
META = {"ASSET.md", "manifest.json", "LICENSE", "LICENCE", "LICENSE.md",
        "LICENCE.md", "COPYING", "NOTICE", "NOTICE.md", "README.md"}

TYPE_MAP = {
    "image": {".png", ".jpg", ".jpeg", ".webp", ".gif", ".bmp", ".tga", ".dds",
              ".hdr", ".exr", ".tif", ".tiff", ".svg", ".ico", ".ktx2"},
    "audio": {".wav", ".mp3", ".ogg", ".flac", ".mid", ".midi", ".aiff", ".m4a"},
    "model": {".glb", ".gltf", ".fbx", ".obj", ".blend", ".dae", ".stl",
              ".usdz", ".vox", ".ma", ".mb", ".3ds"},
    "font": {".ttf", ".otf", ".woff", ".woff2", ".fnt"},
    "video": {".mp4", ".webm", ".mov", ".mkv"},
    "source": {".psd", ".ai", ".aseprite", ".ase", ".kra", ".xcf", ".blend1"},
    "tileset": {".tmx", ".tsx", ".tsj", ".tmj"},
    "archive": {".zip", ".7z", ".rar", ".tar", ".gz"},
}


def kind_of(name: str) -> str:
    ext = Path(name).suffix.lower()
    for kind, exts in TYPE_MAP.items():
        if ext in exts:
            return kind
    return "other"


def human(n: int) -> str:
    for unit in ("B", "KB", "MB", "GB"):
        if n < 1024 or unit == "GB":
            return f"{n:.0f} {unit}" if unit == "B" else f"{n:.1f} {unit}"
        n /= 1024
    return f"{n:.1f} GB"


def parse_front_matter(text: str):
    if not text.startswith("---"):
        return {}, text
    end = text.find("\n---", 3)
    if end == -1:
        return {}, text
    block = text[3:end].strip("\n")
    body = text[end + 4:].lstrip("\n")
    meta = {}
    for line in block.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        m = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if not m:
            continue
        key, val = m.group(1), m.group(2).strip()
        if val.startswith("[") and val.endswith("]"):
            meta[key] = [v.strip().strip("'\"") for v in val[1:-1].split(",") if v.strip()]
        else:
            meta[key] = val.strip("'\"")
    return meta, body


def sha256_of(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def scan_entry(folder: Path, collection: str):
    asset_md = folder / "ASSET.md"
    if not asset_md.exists():
        return None
    meta, body = parse_front_matter(asset_md.read_text(encoding="utf-8"))

    files = []
    for dirpath, dirnames, filenames in os.walk(folder):
        dirnames[:] = sorted(d for d in dirnames if not d.startswith("."))
        for fn in sorted(filenames):
            if fn.startswith("."):
                continue
            p = Path(dirpath) / fn
            rel = p.relative_to(folder).as_posix()
            if rel in META:
                continue
            files.append({"path": rel, "bytes": p.stat().st_size,
                          "type": kind_of(fn)})

    by_type = {}
    for f in files:
        by_type.setdefault(f["type"], []).append(f)

    entry = {
        "slug": meta.get("slug") or folder.name,
        "name": meta.get("name") or folder.name,
        "collection": collection,
        "path": folder.relative_to(ROOT).as_posix(),
        "licence": meta.get("licence", "UNKNOWN"),
        "licence_url": meta.get("licence_url", ""),
        "licence_file": meta.get("licence_file", ""),
        "source": meta.get("source", ""),
        "author": meta.get("author", ""),
        "version": meta.get("version", ""),
        "added": meta.get("added", ""),
        "tags": meta.get("tags", []),
        "notes": meta.get("notes", ""),
        "description": body.strip(),
        "file_count": len(files),
        "total_bytes": sum(f["bytes"] for f in files),
        "types": {k: len(v) for k, v in sorted(by_type.items())},
        "files": files,
    }
    return entry


def main():
    entries = []
    for collection, base in COLLECTIONS:
        if not base.exists():
            continue
        for folder in sorted(p for p in base.iterdir() if p.is_dir() and not p.name.startswith("_")):
            e = scan_entry(folder, collection)
            if e:
                entries.append(e)

    entries.sort(key=lambda e: (e["collection"], e["name"].lower()))

    catalog = {
        "generated_by": "tools/build_catalog.py",
        "collections": {"kits": "Third-party asset kits, original licences kept verbatim.",
                        "own": "Original art by Dr Sohil Momin, PolyForm Noncommercial 1.0.0."},
        "totals": {
            "entries": len(entries),
            "files": sum(e["file_count"] for e in entries),
            "bytes": sum(e["total_bytes"] for e in entries),
        },
        "entries": entries,
    }
    (ROOT / "catalog.json").write_text(json.dumps(catalog, indent=1), encoding="utf-8")

    # ---- CATALOG.md -------------------------------------------------
    L = ["# Catalogue", "",
         f"{catalog['totals']['entries']} collections · "
         f"{catalog['totals']['files']:,} files · "
         f"{human(catalog['totals']['bytes'])}", "",
         "Generated by `tools/build_catalog.py` — do not edit by hand. "
         "Machine-readable version: [`catalog.json`](catalog.json).", ""]

    for collection, title, blurb in [
        ("kits", "Kits — third-party", "Collected asset kits. Each keeps its **original licence**, verbatim, in its own folder."),
        ("own", "Own — original art", "Drawn, generated or composed by Dr Sohil Momin. **PolyForm Noncommercial 1.0.0.**"),
    ]:
        group = [e for e in entries if e["collection"] == collection]
        L += [f"## {title}", "", blurb, ""]
        if not group:
            L += ["_Nothing here yet._", ""]
            continue
        L += ["| Collection | Licence | Files | Size | Types | Tags |",
              "|---|---|---:|---:|---|---|"]
        for e in group:
            types = ", ".join(f"{k} {v}" for k, v in e["types"].items()) or "—"
            tags = ", ".join(e["tags"]) or "—"
            L.append(f"| [{e['name']}]({e['path']}/ASSET.md) | {e['licence']} | "
                     f"{e['file_count']:,} | {human(e['total_bytes'])} | {types} | {tags} |")
        L.append("")

    L += ["## By type", "",
          "A flat index of every file, grouped by asset type: "
          "[`by-type/`](by-type/README.md).", ""]
    (ROOT / "CATALOG.md").write_text("\n".join(L), encoding="utf-8")

    # ---- by-type ----------------------------------------------------
    bt = ROOT / "by-type"
    bt.mkdir(exist_ok=True)
    flat = {}
    for e in entries:
        for f in e["files"]:
            flat.setdefault(f["type"], []).append(
                (e["collection"], e["slug"], e["licence"], f["path"], f["bytes"], e["path"]))

    # drop stale type indexes from a previous run
    keep = {f"{t}.md" for t in flat} | {"README.md"}
    for stale in bt.glob("*.md"):
        if stale.name not in keep:
            stale.unlink()

    index = {}
    for t, rows in sorted(flat.items()):
        rows.sort(key=lambda r: (r[0], r[1], r[3]))
        index[t] = [{"collection": r[0], "entry": r[1], "licence": r[2],
                     "file": r[3], "bytes": r[4], "dir": r[5]} for r in rows]
        L = [f"# {t.capitalize()} — flat index", "",
             f"{len(rows):,} files · {human(sum(r[4] for r in rows))}", "",
             "Every file of this type across the whole repository. "
             "`dir` is the folder the file lives in; the licence shown is the one "
             "that folder carries.", "",
             "| File | Folder | Licence | Size |", "|---|---|---|---:|"]
        for r in rows:
            L.append(f"| `{r[3]}` | [`{r[5]}`](../{r[5]}/ASSET.md) | {r[2]} | {human(r[4])} |")
        L.append("")
        (bt / f"{t}.md").write_text("\n".join(L), encoding="utf-8")

    (bt / "index.json").write_text(json.dumps(index, indent=1), encoding="utf-8")

    R = ["# By-type index", "",
         "The catalogue is organised by **kit** — one folder per collection, each "
         "with its own licence. If you know what kind of file you want rather than "
         "which kit it came from, start here.", "",
         "| Type | Files | Size | Index |", "|---|---:|---:|---|"]
    for t, rows in sorted(flat.items()):
        R.append(f"| {t} | {len(rows):,} | {human(sum(r[4] for r in rows))} | "
                 f"[{t}.md]({t}.md) |")
    R += ["", "`index.json` holds the same data as JSON for tooling.", ""]
    (bt / "README.md").write_text("\n".join(R), encoding="utf-8")

    print(f"catalog: {catalog['totals']['entries']} entries, "
          f"{catalog['totals']['files']} files, {human(catalog['totals']['bytes'])}")


if __name__ == "__main__":
    main()
