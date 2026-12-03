# GAMEASSETS2

<!-- visual:start -->
<p align="center">
  <img src="assets/readme/card.svg" alt="GAMEASSETS2 — GAME ASSESTS COLLECTION 2" width="100%">
</p>
<!-- visual:end -->

The second shelf of the same library. **[GAMEASSETS](../GAMEASSETS)** holds the
character, prop and weapon kits; this repository holds the **environment** kits —
nature, buildings, architecture and the village pieces a world is built from.

The split exists because a single repository of this material passes 2 GB, which
makes every clone slow and trips GitHub's size warnings. Two repositories of
about 1.2 GB each stay usable.

- **[INDEX.md](INDEX.md)** — every kit in **both** repositories on one page, with a "start from what you need" table.
- **[CATALOG.md](CATALOG.md)** — every kit here, its licence, file count and size.
- **[by-type/](by-type/README.md)** — the same files indexed by type.
- **[catalog.json](catalog.json)** — the whole catalogue as JSON.
- **[LICENSING.md](LICENSING.md)** — what you may and may not do, in plain words.

## Which repository has what

| Repository | Holds | Examples |
|---|---|---|
| [GAMEASSETS](../GAMEASSETS) | characters, props, weapons, medieval town pieces | Universal Base Characters, Modular Character Outfits, Fantasy Props, Medieval Village |
| **GAMEASSETS2** (here) | environments, nature, buildings, city | Ultimate Nature, Modular Houses, Modular Architecture, Modular SciFi MegaKit |

If you are looking for a specific kit and cannot find it, check the other
repository before concluding it is missing. The rule for where a new kit goes is
size first, theme second: the environment and nature kits are the heavy ones, so
they live here.

## Layout

```
kits/<slug>/          one folder per kit
  ASSET.md            what it is, where it came from, its licence, how to use it
  LICENSE             the kit's own licence file, untouched
  manifest.json       every file with its size and SHA-256
  files/              the assets

own/<slug>/           art by Dr Sohil Momin — PolyForm Noncommercial 1.0.0
by-type/              flat index: image.md, model.md, …
tools/                build_catalog.py, ingest.py
docs/                 using-assets.md, intake.md, exclusions.md
```

Nothing is in `own/` here yet; the original art lives in GAMEASSETS.

## Licences

Every kit in this repository is **CC0 1.0** — public domain, commercial use
allowed, no attribution required. Each folder keeps the author's own licence file
verbatim as `LICENSE`, and nothing here relicenses it.

Two kits from the source archive are **not** in either repository, because their
licence forbids redistributing the assets. The reasoning is in
[docs/exclusions.md](docs/exclusions.md).

## Adding a kit

```bash
python tools/ingest.py <archive.7z> --slug <author-topic> --name "<Name>" \
  --source <url> --licence CC0-1.0 --author "<Author>" --tags a,b,c
```

Full procedure, including the size rule and what to do when an archive arrives
in parts: [docs/intake.md](docs/intake.md).