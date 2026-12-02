# Kits

Third-party asset kits, one folder each. Every folder keeps the licence the kit
was published under, verbatim, as `LICENSE`.

| Folder | What |
|---|---|
| `<slug>/ASSET.md` | what the kit is, where it came from, its licence, how to use it |
| `<slug>/LICENSE` | the kit's own licence text, untouched |
| `<slug>/manifest.json` | every file with its size and SHA-256 |
| `<slug>/files/` | the assets |
| `_TEMPLATE/` | the shape a new entry should take |

To add one:

```bash
python tools/ingest.py <archive.7z> --slug <slug> --name "<Name>" \
  --source <url> --licence CC0-1.0 --author "<Author>" --tags a,b,c
```

Full procedure: [../docs/intake.md](../docs/intake.md).

Nothing is in this folder yet. The catalogue will fill as kits arrive.
