# Adding a kit

The procedure for turning a downloaded archive into a documented entry.

## One command

```bash
python tools/ingest.py ~/Downloads/kenney-platformer.7z.001 \
  --slug kenney-platformer \
  --name "Kenney Platformer Pack" \
  --source https://kenney.nl/assets/platformer-pack \
  --licence CC0-1.0 \
  --author "Kenney" \
  --tags 2d,platformer,sprites,tiles
```

What it does, in order:

1. **Checks the volumes.** For a `.7z.001/.002/…` set it finds every part, confirms
   the numbering has no gaps, and refuses to start if one is missing. A truncated
   multi-volume archive extracts to garbage, so this check runs first.
2. **Extracts** into `kits/<slug>/files/`, collapsing a single wrapper folder so
   `files/` is the kit's real root.
3. **Finds the licence** inside the archive — `LICENSE`, `LICENCE`, `COPYING`,
   `NOTICE`, in any case, at the shallowest level — and copies it verbatim to
   `kits/<slug>/LICENSE`. If `--licence` is omitted it reads the text and works
   out the identifier (CC0, CC BY, CC BY-SA, MIT, Apache, GPL).
4. **Writes** `ASSET.md` and `manifest.json`, with a SHA-256 per file.
5. **Rebuilds** `CATALOG.md`, `catalog.json` and `by-type/`.

It refuses to overwrite an existing slug. It does not commit — you review first.

## After it runs

Read `kits/<slug>/ASSET.md` and fix two things by hand:

- **The description.** The script writes a placeholder. Replace it with what the
  kit actually contains and what it is good for — that paragraph is the reason
  anyone opens the folder.
- **The tags.** Be specific. `2d, sprites, fantasy` finds the kit; `art` does not.

Then commit:

```bash
git add kits/<slug> CATALOG.md catalog.json by-type
git commit -m "kit: add <name> (<licence>)"
```

One commit per kit. A kit is a unit — you should be able to revert one without
touching another.

## Naming

- **Slug:** lowercase, hyphenated, `author-topic`. `kenney-platformer`,
  `opengameart-dungeon-crawl`. Keep the author in the name; two packs called
  "platformer" is the normal case, not the exception.
- **Never rename files inside `files/`.** The kit's own code, documentation or
  atlas coordinates may reference them by name. Add a `RENAMED.md` if you must.
- **Keep the original folder structure** inside `files/`. It often encodes the
  kit's own organisation, and destroying it makes the kit harder to compare with
  its upstream.

## When the archive has no licence file

Stop and look it up before adding it. An asset pack with no stated licence is
**all rights reserved by default** — that is what copyright law does in the
absence of a grant, whatever the download page implied.

- Find the licence on the page you downloaded it from, and pass it with
  `--licence` and `--licence-url`.
- Save a copy of the licence text as `kits/<slug>/LICENSE`, even if you had to
  copy it from a web page.
- If you cannot establish a licence, do not add the kit. Write it down in
  [exclusions.md](exclusions.md) instead, with the reason.

## Storage

Binaries are committed **directly**, not through Git LFS. Two reasons: anyone
browsing this library should not have to install git-lfs first, and the payload
is kept inside the repository's size budget by choosing which kits go in rather
than by pushing the bytes elsewhere.

The budget is **about 800 MB** for the whole repository. GitHub starts warning at
1 GB and the clone cost is paid by every visitor, so a kit only goes in if it
earns its space:

| Rule | Why |
|---|---|
| A kit under ~100 MB | fits comfortably; commit it whole |
| A kit over ~200 MB | host the archive as a release asset, keep the documentation and manifest here |
| A kit that ships the same models in FBX, OBJ and glTF | that is normal for these packs — keep all three, it is how the author shipped them |

If a heavy kit is genuinely needed in the repository, compress the textures
first (2K PNG to WebP typically cuts 60–70%) and record in `ASSET.md` that the
files were converted, because a modified kit is no longer byte-identical to the
original.

When a kit's payload is hosted elsewhere, its `ASSET.md` says so under
**Contents**, and the folder still holds `LICENSE` and `manifest.json` — so the
licence and the file list survive even when the bytes do not.

## Multiple parts of one kit arriving separately

If a kit arrives as several unrelated archives (not `.001/.002` volumes but
`part1.7z`, `part2.7z`), ingest the first with the real slug, then for the rest:

```bash
python tools/ingest.py part2.7z --slug kenney-platformer-part2 --name "… (part 2)" …
```

and merge by hand into `kits/kenney-platformer/files/`, deleting the temporary
`part2` folder afterwards, then rebuild the catalogue. Tell the difference up
front: volumes of one archive extract as a set; separate parts each extract on
their own.
