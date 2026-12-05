# Tanner's Big Rescue 2.0: handoff

## What this is
A remake of my kids' browser platformer **Tanner's Big Rescue**, swapping the code-drawn art for **PixelLab pixel-art sprites**. The original game stays playable and untouched. 2.0 lives next to it in my GitHub repo.

- **Repo:** `wupinstick-lab/Games`, branch `main`. GitHub Pages serves it at https://wupinstick-lab.github.io/Games/
- **Original:** `Tanners-Big-Rescue/index.html`. Don't change it unless I ask.
- **2.0:** `Tanners-Big-Rescue-2/index.html` plus `Tanners-Big-Rescue-2/sprites/`. It will be at https://wupinstick-lab.github.io/Games/Tanners-Big-Rescue-2/
- **Full repo rules** (layout rules, level data format, how I like to work): see `CLAUDE.md`.

## Status (Dec 4, 2026)
- **Done:**
  - 2.0 was built from the current original (including the Goblin King boss).
  - Tanner's PixelLab sprite is wired in for idle, run, jump, sword slash and hurt, on the world map and in the ending too.
  - It was tested in a browser with no errors.
  - A preview was published as a Claude artifact.
- **Not yet done:** uploading the `Tanners-Big-Rescue-2` folder to GitHub. I have it as `Tanners-Big-Rescue-2.zip`.

## How 2.0 differs from the original (code)
- **Save keys:** `tanner2Save`, `tanner2Audio`, `tanner2Bonus`, so 2.0 never touches the original's progress.
- **Title:** "Tanner's Big Rescue 2.0", in `<title>` and on the title card.
- **Sprite system:** the original drawing function was renamed `drawTannerVec`. A new `drawTanner(p)` draws from `sprites/tanner.png` and falls back to `drawTannerVec` if the image doesn't load. The config object is `TSPR`:
  - Cell size **96×96**. The character is 64 px tall inside the cell, with **feet at y=78**, horizontally centered at x=48.
  - Drawn at **scale 0.78**, with image smoothing off.
  - The sprite faces **east**; the game mirrors it with `ctx.scale(face,1)`.
  - Rows: `{idle:[1,4], slash:[2,9], run:[3,8], hurt:[4,6], jump:[5,8]}` as [row, frame count].
  - `tannerFrame(p)` picks the animation and frame:
    - **slash:** spread over `P.atk` (0.32 s)
    - **hurt:** frames 2–4 while `p.inv > 1.15`
    - **jump:** frame 3 rising, 4 at the top, 5 falling, chosen by `p.vy`
    - **run:** by `p.anim`
    - **idle:** by time
  - The white sword swoosh arc is still drawn over the slash.
- **Hitboxes are unchanged** (Tanner is 22×38), so physics and level layouts behave exactly like the original.

## Tanner sprite sheet (from PixelLab)
- **Files:** `tanner-spritesheet.png` (864×576) and its `.json`. In 2.0 the PNG is saved as `sprites/tanner.png`.
- **Layout:** 9 columns of 96 px cells.

| Row | Contents | Frames |
|---|---|---|
| 0 | Rotations (east, west) | 2 |
| 1 | Breathing Idle | 4 |
| 2 | Sword slash | 9 |
| 3 | Running | 8 |
| 4 | Taking Punch (used as hurt) | 6 |
| 5 | Jumping | 8 |

## PixelLab settings to keep everything consistent
- **Palette:** Endesga 32
- **Size:** 64×64 character, **side view, facing east**
- **Style image:** use Tanner's sprite for every new character
- **Export:** "Spritesheet (PNG + JSON)"
- **Tanner's description:** a 9-year-old boy with light reddish-brown hair, a green t-shirt with a gold star, blue jeans, white sneakers, a red cape and a small silver sword with a gold handle.

## Goblin
`sprites/goblin.png` comes from PixelLab Pro: 48 px character, 64 px cells, feet at y=54, center x≈33, drawn at scale 0.72.
- **Row 1:** "bopped" (9 frames: falls flat with dizzy stars), played over the 0.6 s squish and faded at the end.
- **Row 2:** walking (6 frames).
- It faces east and is mirrored by `vx`. The config is `GOB`, with `drawGoblinVec` as the fallback.
- The Goblin King's minions use the same sprite.

## Caroline
`sprites/caroline.png` comes from PixelLab and **faces the viewer** (south). It uses 84 px cells, feet at y=70, center x=42, drawn at scale 0.62 so she's toddler-sized next to Tanner.
- **Row 1:** worried idle (7 frames), shown in the cage before the key is found.
- **Row 2:** happy cheer and hop (7 frames), shown once the key is found, in the rescue ending and next to the giant star in the bonus level.

The config is `CARO`, with `drawCarolineVec` as the fallback.

## Goblin King
`sprites/goblin-king.png` comes from PixelLab Pro (96 px canvas, the goblin as style image, Endesga 32). It uses 112 px cells, feet at y=94, center x=58, drawn at scale 0.95 so he stands about 74 px tall, the same as the old drawn king. It faces east and is mirrored by `b.face`.
- **Row 0:** walk (5 frames), played forward and back while he walks, and frame 0 while he waits by the throne.
- **Row 1:** angry stomp (7 frames), looped during the intro roar. Frame 3 is used while he jumps.
- **Row 2:** hurt (7 frames), played over the first 0.8 s of each bop.
- **Row 3:** defeated (9 frames), played over 1.3 s, then he holds the sitting pose until he vanishes.

The dizzy stars and the golden key on his belt are still drawn in code. The config is `KING` and `kingFrame(b)` picks the frame; `drawKingVec` is the fallback. **His hitbox is unchanged** (50×60). The PixelLab character (all 8 rotations and spare takes) is saved in `_assets/goblin-king/`.

## Golden key
`sprites/key.png` comes from PixelLab Pro Flash: one upright 32×32 frame (bow on top, teeth on the right). The config is `KEY`.
- `keyUpright(x,y)` draws the key pickup (the one the Goblin King drops), over the existing gold glow.
- `keyShape(x,y)` draws it turned on its side (bow left, teeth down), like the old drawn key, for the HUD icon and the key on the Goblin King's belt.
- `keyShapeVec` is the fallback, the old drawn key.

## Bat
`sprites/bat.png` is the bat from **SunnyLand Enemies 1** by ansimuz (CC0): 3 flight frames of 53×57 side by side, facing right, played 0-1-2-1 and drawn at scale 0.78. It's mirrored by flight direction. When bopped, the code spins, shrinks and fades it, since the pack has no bopped frames. The config is `BAT`, with `drawBatVec` as the fallback.

## Heart
`sprites/heart.png` comes from PixelLab, with 32 px cells. Row 0 is a still frame, used for the life hearts in the top-left HUD. Row 1 is a 9-frame beat, used for heart pickups. The config is `HEART`, with a fallback to the drawn heart.

## Stars
`sprites/star.png` is a PixelLab star (32×32 cells). Row 0 is a still frame, used for the HUD icon. Row 1 is a 9-frame spin with a sparkle, used for every star in every level. The config is `STAR`, with a fallback to the drawn star.

## Flags
The checkpoint and goal flags come from PixelLab (exported as spritesheets; the ZIPs are in `_assets`). Each sheet has a still frame in row 0 and a 9-frame wave in row 1, played at 8 fps.
- `sprites/flag-check-gray.png` and `sprites/flag-check-green.png`: 64 px cells, pole center x=26.5, bottom of the stone base y=49. Gray until Tanner passes the checkpoint, then green.
- `sprites/flag-goal.png`: 96 px cells, pole center x=41.5, base bottom y=72. Used at the end of every level that doesn't end at the cage or the giant star.
- All three are drawn at 3× with smoothing off, the pole lined up where the old drawn pole was and the base sunk 2 px into the ground.

The config is `FLAGS`, and `drawFlag(x,on,big)` picks the sheet. `drawFlagVec` is the fallback, the old drawn flags, used for any flag image that fails to load. Flags have no hitbox, so nothing about the checkpoint or finish line changed.

## Scenery (started)
**Sunny Meadow** now uses the **Sunny Land** pack by ansimuz (CC0, no credit needed; files are in `sprites/sunnyland/`):
- **Ground:** `tileset.png`, 16 px tiles drawn at 2×. The 9-slice is at x 16/48/80, y 16 (grass top) and 48 (dirt).
- **Ledges:** the floating grass pieces at (240/272/304, 224).
- **Spikes:** `spikes.png`.
- **Background:** `back.png` (sky and sea) and `middle.png` (jungle hills, parallax).

The code is in `drawBgSL` and `drawTilesSL`. It's used when `L.theme==='meadow'` and all 4 images have loaded; otherwise the game falls back to the drawn scenery. (Stars, goblins and flags now have their own sprites too.)

**SunnyLand Forest** (also by ansimuz) is planned for Whispering Woods, and **Fort of Illusion** for Goblin Castle.

## Sword
In 2.0, Tanner has his sword from the start. `SAVE.sword` is forced to true, there's no sword-in-the-stone pickup in Level 1, and the sword button shows from the beginning. The Level 1 intro text says so.

## World map
The map is built from tiles of the **16x16 Puny World Tileset** (Shade, CC0) in `sprites/overworld/overworld.png`. That sheet is packed from the original pack by `tools/build-overworld.py` (the layout is written at the top of the script and next to `OW` in the code).
- **Grid:** 16 px tiles drawn at 2× (3× when the screen's short side is 640 px or more), image smoothing off. `owGrid()` sizes the grid to the screen, so it fits portrait and landscape.
- **Level spots:** the same `NODES_L`/`NODES_P` positions as before, snapped to the middle of a tile and kept off the beach. Taps, arrow keys, locks, star counts and the PLAY panel are unchanged.
- **Island:** sea around the edge (rounded corners and a few small bays), a ring of sand beach, grass inside. The sea is animated with 4 frames at 0.4 s each.
- **Road:** a dirt road steps from each level to the next, following the straight line between them. Tanner walks along it (`owAlong`). The dotted line to Rainbow Sky is still drawn on top.
- **Edges:** the road, beach, sea and ground patches are "autotiled" a quarter tile at a time from a 3×3 blob plus an inner-corner tile, so corners and edges join up properly.
- **Worlds:** each spot sits on a patch of its world's ground (dirt, dirt, rock, snow, dark ash, stone, and pink candy once Rainbow Sky is open), and the grass around it gets that world's props: fruit trees in the meadow, pine forests in the woods, rocks near the caves, snowy pines near Frosty Peaks, dark rocks and stumps near the volcano, gray rocks near the castle, palms near Rainbow Sky and on the beach.
- **Same every time:** props and bays come from a hash of the tile position, not `Math.random`, so the map looks the same on every load at a given screen size. Nothing is placed on the road, on a level spot, next to it, or in the two tiles above it, where the landmark goes.
- **Speed:** the finished map is drawn once into 4 off-screen canvases (one per water frame) and rebuilt only when the screen size changes or Rainbow Sky opens.
- **Landmarks:** PixelLab sprites, see **Map landmarks** below.
- **Fallback:** if `overworld.png` doesn't load, the old drawn map (gradient sea, rounded island, curved road) is used.
- **Code:** `OW`, `owGrid`, `owBuild`, `owRender`, `owRoute`, `owAlong`, and `drawMap`.

## Map landmarks
Each level spot on the world map has an animated PixelLab landmark standing just above it, in `sprites/landmarks/`:

| Level | File | Loop |
|---|---|---|
| Sunny Meadow | `cottage.png` | chimney smoke, 7 frames |
| Whispering Woods | `pine-trees.png` | trees sway, 5 frames, played forward then back |
| Crystal Caves | `cave.png` | crystals glow, 7 frames |
| Frosty Peaks | `mountain.png` | falling snowflakes, 7 frames |
| Volcano Valley | `volcano.png` | smoke and bubbling lava, 7 frames |
| Goblin Castle | `castle.png` | waving flag, 7 frames |
| Rainbow Sky | `rainbow-cloud.png` | rainbow shimmer and sparkles, 7 frames |

- **Sheets:** 64 px cells (the cottage's are 64×84, with 20 empty rows on top so the chimney smoke has room to rise; PixelLab drew the smoke beside the house and it was moved onto the chimney by hand). Row 0 is the still frame and row 1 the loop. Everything is Endesga 32. They were made with PixelLab Pro Flash (64×64 object, high top-down, the cottage as the style image) and animated with v3. The originals and spare takes are in `_assets/landmarks/`.
- **Drawing:** `drawLandmark(i,x,y,sc,faded)`, called from `drawMap`, with the config in `LM` (`n` frames, `h` = cell height, `foot` = the bottom of the art in the cell, `pp` = play forward then back). The loop runs at 6 fps, and each landmark starts at a different point in its loop so they don't move in step.
- **Size:** 1× on 32 px map tiles (phones) and 1.5× on 48 px tiles (tablets), so a landmark fits the two-tile gap the map keeps free above each spot. The art's bottom sits at `y - R*.45`, just behind the level circle, so the number, star count and road stay visible. Image smoothing is off.
- **Locked levels:** drawn at 60% opacity, at full size so the pixels stay crisp. (The old drawn icons were shrunk to 90% instead.)
- **Fallback:** if a landmark's image fails to load, the old drawn `mapIcon` is used for that spot only.
- **Unchanged:** the map layout, level order, locks and controls.

## Next steps (in order)
1. Upload the `Tanners-Big-Rescue-2` folder to GitHub, and add 2.0 to `README.md`.
2. ~~The **Goblin King** (boss).~~ Done. Tanner, Caroline, the goblin, the bat and the Goblin King are all done.
3. The remaining items (spring, fireball, cage). The key and the flags are done. See ART.md.
4. **Tilesets and backgrounds** for the other five worlds. Sunny Meadow uses Sunny Land; SunnyLand Forest and Fort of Illusion are planned for Woods and Castle, and PixelLab's tileset generator for the rest. Keep one consistent pixel style.
5. Each new sprite follows the same pattern as Tanner: a `sprites/<name>.png`, a config like `TSPR`, and the code-drawn version as the fallback.

## Art guide
See `ART.md` for the style rules, PixelLab settings, ready-to-paste prompts and the status of every piece of art.

## Who plays
My son Tanner (9) and daughter Caroline (3), mostly on phones and tablets. Keep it kid-friendly: enemies get "bopped," not killed.
