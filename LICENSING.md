# Licensing

Three kinds of file live in this repository, and they do not share a licence. The
folder a file sits in tells you which rules apply.

## 1. Third-party kits — `kits/<slug>/`

Each kit keeps the licence it was published under, verbatim, as
`kits/<slug>/LICENSE`. That file is the authority. This repository does not
relicense it, reword it, or add conditions to it.

Most of what is collected is **CC0 1.0** — the author has waived copyright
entirely. With CC0 you may:

- use the assets in a commercial game, and sell that game;
- modify, recolour, slice and rebuild them;
- redistribute them, including inside a paid asset pack.

Attribution is not required. It is still the decent thing to do, and
[docs/using-assets.md](docs/using-assets.md) shows how to keep one credits file
that covers everything.

Some kits are **CC BY**, **CC BY-SA** or **MIT** instead. Those carry obligations:

| Licence | You must | Share-alike? |
|---|---|---|
| CC0 1.0 | nothing | no |
| CC BY 4.0 | credit the author, link the licence, say what you changed | no |
| CC BY-SA 4.0 | the same credit, **and** licence your derivative under CC BY-SA | yes |
| MIT | keep the copyright notice and permission text | no |
| OFL (fonts) | keep the OFL text, do not sell the fonts on their own | no — but derivative fonts must stay OFL |

If a kit's `ASSET.md` and its `LICENSE` ever disagree, **the `LICENSE` wins** and
the `ASSET.md` is a bug — fix it.

## 2. My own art — `own/<slug>/`

**PolyForm Noncommercial 1.0.0.** Full text:
[LICENSE-PolyForm-Noncommercial-1.0.0.md](LICENSE-PolyForm-Noncommercial-1.0.0.md).

In plain words, you may use these assets for:

- personal projects, prototypes, game jams, coursework;
- anything that does not bring in money — a free game, a free app, a portfolio;
- a charity or a non-profit, provided the use is not itself a commercial one;
- study, reference and teaching.

You may not use them for:

- a game or app you sell, or one with ads, in-app purchases or a paid tier;
- client work, or anything delivered as part of paid work;
- a commercial product, even a free one that exists to promote a paid product;
- reselling them, or shipping them inside an asset pack of your own.

**Want a commercial licence?** Ask. Say what the project is and I will answer
with terms — usually a one-off fee, sometimes free for a small project. Contact:
sohilmomin2000@gmail.com.

### Provenance, stated plainly

Most of `own/` was harvested from my other repositories, where that same art
carried an **all-rights-reserved** notice. This folder is a deliberate relicensing
by the copyright holder — mine — to PolyForm Noncommercial. The old notice is not
being contradicted; it is being superseded, for these copies, by a broader grant.

Two exceptions worth knowing:

- `own/aethelgard-mod-art/files/ai-art/` was produced with a generative image
  model. Copyright in generative output is unsettled in several jurisdictions. My
  grant is given in good faith, but I cannot grant more than I hold.
- `own/aethelgard-example-graphics/` and `own/aethelgard-vector-overhaul/` were
  rendered by MIT-licensed scripts. The **scripts** are MIT; the **images** are
  PolyForm Noncommercial, as stated here.

## 3. Third-party material that is not in this repository

Deliberately excluded: vendored art from other open-source projects, brand logos,
media thumbnails, public-domain book covers. See
[docs/exclusions.md](docs/exclusions.md) for the list and the reasoning.

## If you redistribute anything from here

1. Keep the `LICENSE` file next to the files. A licence that travels with the
   assets is the whole point of this layout.
2. Keep `ASSET.md` too — it records the author and the origin, which is what a
   CC BY or MIT licence requires you to preserve.
3. Do not mix `own/` files into a commercial build, even by accident. Check the
   folder, not the file name: the folder is the unit of licensing.
4. Do not claim authorship of art you did not make.

## Trademarks are not licensed

A licence on an image is not a licence on a name or a logo. Nothing here grants
rights to any trademark, character name or brand mark. If a sprite resembles a
well-known character, that resemblance is not permission.
