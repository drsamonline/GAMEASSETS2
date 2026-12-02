# What was scanned, and what was left out

The own-asset harvest started as a sweep of all 206 repositories on the
`drsamonline` account. This file records what that sweep found and why most of it
is not in this repository — so the decision is auditable and does not have to be
made twice.

## The sweep

| | |
|---|---|
| Repositories scanned | 206 |
| Files matching an asset extension | 14,947 |
| Kept | 953 |
| Left out | 13,994 |

Matching extensions: images (png, jpg, webp, gif, svg, bmp, tga, dds, hdr, exr,
tif), audio (wav, mp3, ogg, flac, mid), models (glb, gltf, fbx, obj, blend, dae,
stl, usdz, vox), fonts (ttf, otf, woff, woff2), video (mp4, webm), and source
formats (psd, aseprite, ai).

## Left out, by reason

| Reason | Files | Example |
|---|---:|---|
| Media-catalogue thumbnails, not game art | 7,706 | `LARGE_GLOBE/assets/img/thumb/*.webp` — film and TV thumbnails |
| Third-party brand logos | 1,432 | `skills/skills/logo-design/assets/library/svg/500px.svg`, `adonisjs.svg` |
| Vendored art from other open-source projects | 979 | SerenityOS icons in `The_Browser`, NetSurf themes in `nodus`, 7-Zip GUI images in `ziptastic` |
| Screenshots, app icons, favicons, badges | 2,991 | `docs/assets/app-desktop.png`, `icon-192.png`, `badge-build.svg` |
| Other project imagery, not reusable art | 1,839 | course material graphics, page thumbnails |

### Why each one was excluded

**Media thumbnails (`LARGE_GLOBE`).** 225 MB of posters and thumbnails for a
media index. They are not game art, they are not made by the account owner, and
committing them would multiply the repository's size for nothing.

**Brand logos (`skills/logo-design`).** 1,432 SVGs of company marks — 500px,
AdonisJS, ActiveCampaign and so on. A logo library is useful, but these are
third-party trademarks, not original art. Putting them under a PolyForm grant
would assert a licence over someone else's marks, which is exactly the mistake
this repository is built to avoid. Use the library in place, in the `skills` repo.

**Vendored art.** `The_Browser` carries SerenityOS and Ladybird resources,
`nodus` carries NetSurf themes, `ziptastic` carries 7-Zip's GUI images. All three
are other projects' art under their own licences, sitting inside a fork. Copying
them here would detach them from their licence and their attribution.

**Screenshots, icons and badges.** These document an app rather than serve as
material for one. A screenshot of a game is not an asset for a game.

**Other project imagery.** Course graphics, page thumbnails, generated
decorations — specific to one page and not reusable.

## What was kept, and why

Only files that are **made by the account owner** and **usable as art or UI in
another project**:

| Kept | Files |
|---|---:|
| Aethelgard sprite set | 288 |
| Aethelgard mod art packs | 172 |
| Aethelgard vector overhaul | 204 |
| Aethelgard example graphics | 59 |
| drsamonline project badges | 198 |
| drsamonline icons and achievements | 16 |
| Hellgate key art | 14 |
| Retro Strike branding | 2 |

Every kept file is listed with its origin in the `manifest.json` beside it.

## Repositories with nothing to take

The remaining repositories had no asset files at all, or only screenshots and
favicons. Several are single-file apps that generate every texture, mesh and
sound at runtime — `neon-engine`, `retro-strike`, `eldervale`, `Hellgate`'s in-game
art — so there is no art to harvest by design. That is a feature of how those
projects are built, not an oversight in the sweep.

## Re-running the sweep

The scan used the GitHub tree API per repository. To repeat it after new
repositories are added:

```bash
gh repo list drsamonline --limit 300 --json name --jq '.[].name' | while read r; do
  gh api "repos/drsamonline/$r/git/trees/HEAD?recursive=1" \
    --jq '.tree[]|select(.type=="blob")|.path' \
    | grep -Ei '\.(png|jpe?g|webp|gif|svg|glb|gltf|fbx|obj|wav|mp3|ogg|ttf|otf|woff2?)$' \
    | sed "s|^|$r/|"
done > asset-sweep.txt
```

Then read the list against the rules above before copying anything in.

---

# The December 2026 GAMEASSETS archive

The 14-volume archive (`GAMEASSETS.7z.001`–`.014`, 1.47 GB compressed) extracted to
**2.62 GB across 8,674 files in 23 kits**. Twenty-three packs, but not twenty-three
licences — and not all of them may be published.

## Licence split

| Licence | Kits | May be redistributed? |
|---|---:|---|
| CC0 1.0 — Quaternius | 15 | yes, unconditionally |
| CC0 1.0 — Kenney | 5 | yes, unconditionally |
| **Quaternius Asset License (QAL) v1.0** | 2 | **no** |
| No licence file found | 1 | **no** — treat as all rights reserved |

## The two QAL kits — why they are not in this repository

`Characters - Fantasy Races Kit` and `Bestiary - Dungeon Monsters Kit` ship a
licence file that says, in the author's own summary:

> You can use these assets, free of charge, in personal, educational, and
> commercial games and other projects, with no credit required. You just can't
> resell or redistribute the assets themselves as assets.

Using them in a game you sell is explicitly allowed. Publishing the raw files in
a public repository is not — that is redistributing the assets as assets, which
is the one thing the licence forbids. They stay out.

If you need them for a project, download them from <https://quaternius.com>
yourself and keep them inside that project, where the licence permits it.

## The kit with no licence

One folder in the archive — `drive-download-20261202T091033Z-1-001`, containing
`Characters/`, `Environment/`, `Guns/` and `Texture/` — has no licence file of any
kind. In copyright law the absence of a grant means the author keeps every right.
Until the source page or a licence file is found, it is not added.

## Where each kit lives

The twenty CC0 kits are split across two repositories by theme, so neither grows
past about 1.2 GB.

**In [GAMEASSETS](../GAMEASSETS) — characters, props, weapons, medieval town pieces (1.2 GB):**

| Kit | Size |
|---|---:|
| Modular Character Outfits — Fantasy | 306 MB |
| Medieval Village MegaKit | 174 MB |
| Fantasy Props MegaKit | 163 MB |
| Stylised characters and items | 149 MB |
| Universal Base Characters | 133 MB |
| Animals | 129 MB |
| Universal Animation Library | 64 MB |
| Weapons | 58 MB |
| Weapon attachments | 35 MB |
| Kenney Fantasy Town Kit | 11 MB |
| Kenney Scribble Planes | 1 MB |

**In this repository — environments, nature, architecture, city (1.1 GB):**

| Kit | Size |
|---|---:|
| Ultimate Nature | 471 MB |
| Archery progression pack | 250 MB |
| Stylized Nature MegaKit | 122 MB |
| Modular houses | 118 MB |
| Modular architecture | 106 MB |
| Modular SciFi MegaKit | 65 MB |
| Kenney Skyboxes: Space | 8 MB |
| Kenney City Kit: Roads | 7 MB |
| Kenney Tiny City | 0.1 MB |

The dividing line is what you reach for: something that goes **on a character or
in its hands** lives in GAMEASSETS; something you **build a world out of** lives
here.

Two packs arrived as Google Drive folders and lost their names on the way:
`drive-download-…091019` is the nature pack, `…091121` the weapons pack, and so
on. They are identified above by what is inside them.
