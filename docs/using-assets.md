# Using these assets

Practical notes for the moment you drop a file into a game or an app.

## Formats you will meet here

| Format | Where it fits | Watch out for |
|---|---|---|
| `.webp` | every modern browser, Unity 2021+, Godot 4 | older engines cannot read it — convert to PNG |
| `.png` | everything | large; pack into an atlas if you have hundreds |
| `.svg` | web UI, icons, HUD, Godot 4 via ImageMagick | not readable by Unity or GameMaker at runtime |
| `.wav` | anything | uncompressed; convert to `.ogg` for web builds |
| `.ogg` | web, Godot, Unity | not supported by Safari on older iOS |
| `.glb` | Godot, Three.js, Babylon, Unity (via plugin) | `.gltf` + `.bin` + textures travels badly — prefer `.glb` |
| `.fbx` | Unity, Unreal, Blender | re-import on every engine update |

## Slicing a sprite sheet

Several kits ship one atlas instead of loose files. In Godot 4:

```gdscript
# AtlasTexture — one region of a sheet
var tex := AtlasTexture.new()
tex.atlas = preload("res://assets/atlas-items.webp")
tex.region = Rect2(32 * 3, 0, 32, 32)   # column 3, row 0, 32×32 tiles
$Sprite2D.texture = tex
```

In Unity, set **Sprite Mode: Multiple**, open the Sprite Editor, then *Slice →
Grid by Cell Size*. Keep the pivot at bottom-centre for characters and centre for
icons — mixing them is the usual cause of a character who sinks into the floor.

## Recolouring vector art

`own/aethelgard-vector-overhaul/files/svg/` and the icon sets are plain SVG with
no embedded raster. To recolour without touching the file:

```css
.icon--danger svg path { fill: #c0392b; }
```

or, in an engine, treat the SVG as a mask. Because they are vector, they stay
sharp on a 4K display and cost nothing to ship at any size.

## One credits file for everything

Keep `CREDITS.md` in your project and append a row every time you take something
from this library. CC0 needs no attribution, but a single file that answers "where
did this come from" saves you an afternoon when a licence question arrives.

```markdown
| Asset | From | Author | Licence | Changed? |
|---|---|---|---|---|
| Platformer tiles | GAMEASSETS kits/kenney-platformer | Kenney | CC0 1.0 | recoloured |
| Arena backgrounds | GAMEASSETS own/aethelgard-sprites | Dr Sohil Momin | PolyForm NC 1.0.0 | cropped |
```

For CC BY and CC BY-SA you must also link the licence and say what you changed —
the `Changed?` column is exactly that statement. Ship `CREDITS.md` next to the
build, or put it behind an in-game "Licences" screen.

## Keeping a project's copy in sync

Do not edit files in place in your project and hope to remember what changed.
Copy the folder you need into `vendor/assets/` in the project, and record the
source folder and commit in `CREDITS.md`. When the library updates, diff the two
folders rather than re-copying over your edits.

```bash
# what changed upstream since you vendored it
diff -rq vendor/assets/kenney-platformer /path/to/GAMEASSETS/kits/kenney-platformer/files
```

## Budgets worth knowing

- **Mobile:** keep a texture atlas under 2048×2048; a 4 MB atlas costs 16 MB of
  VRAM once decompressed.
- **Web:** every `.wav` you ship is a download. Convert to `.ogg` at 96–128 kbps
  for sound effects.
- **Load time:** 100 small files cost far more than one atlas, because each is a
  separate request. Pack them.
