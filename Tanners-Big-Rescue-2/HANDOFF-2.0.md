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

## Goblin King's throne
`sprites/throne.png` is a PixelLab throne: one 128×128 frame, the normal (still) state, cut from row 0 of the export in `_assets/throne/throne.png`. That export also has a 9-frame gem-glow animation in row 1, which isn't used. It's shown in Goblin Castle whenever the level has the boss, before and during the fight. `drawThrone()` draws it before the tiles, so it's always behind Tanner and the King, at scale 1.15 with the art's centre (x 62) on the old throne's centre and its bottom (y 117) on the floor. That makes it about as tall as the old drawn throne. The config is `THRONE`, and the old drawn throne is the fallback.

## Cage
`sprites/cage.png` comes from PixelLab: two 128×128 cells side by side. Column 0 is the closed cage with a gold padlock, shown from the start of Goblin Castle until Tanner opens it with the golden key. Column 1 is the open cage with the door swung out, shown in the rescue ending (`state==='win'`). There's no padlock glint, because the PixelLab cage has no animation.
- **Size and spot:** the art spans x 32–91 (centre 61.5) and stands on y 116. It's drawn at scale 1.25, centred on the old cage's centre and standing on the ground, so it's about as tall as the old drawn cage with its dome.
- **Caroline:** drawn first, so the bars pass in front of her. She stands on the cage floor (`floor`, 15 art px above the bottom) and 12 px left of centre (`carX`), in the open space beside the door, whose bars are thick. In the ending she hops out exactly as before.
- **"Help!" bubble:** above the cage's ring, blinking until the key is found.
- **Unchanged:** the cage's hit area, the key and unlock logic, the Goblin King fight and the ending.
- The config is `CAGE`, with the old drawn cage in `drawCage()` as the fallback. The original downloads are in `_assets/cage/`.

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

Whispering Woods uses **Forest of Illusion** and Goblin Castle uses **Fort of Illusion** (both by ansimuz); Crystal Caves uses the **Super Pixel Cave** tileset. See ART.md.

**Volcano Valley** uses PixelLab art in `sprites/volcano-px/` (see ART.md), chosen over the Tio Aimar Volcano Pack after a side-by-side test:
- **Ground:** `tiles.png`, drawn with the same dual grid and `RSW` lookup as Rainbow Sky. Solid tiles are flipped by a hash of their spot so the cracks don't line up in a grid.
- **Ledges and moving platforms:** whole slabs, `ledge4.png` (every ledge here is 4 tiles) and `ledge3.png` (both moving platforms are 3). Any other length is built from the 4-tile slab's ends and middle (`vpLedge`).
- **Background:** `back.png` (sunset sky, parallax 0.05) and `middle.png` (distant volcanoes, parallax 0.15), both 2× with every other copy mirrored, under a light warm haze so the ground and ledges stand out. The rising embers are drawn the same as before.
- **Code:** `VP`, `useVP`, `vpLedge`, `drawTilesVP`, `drawBgVP`. If any of the 5 images fails to load, the Tio Aimar scenery (`VO`, `sprites/volcano/`) is used, then the drawn one.
- **Unchanged:** the lava strip, fireballs, layout, stars and hitboxes.

**Frosty Peaks** uses PixelLab art in `sprites/snow-px/` (see ART.md), chosen over the Tio Aimar Snow Pack after a side-by-side test:
- **Ground:** `tiles.png`, ice blocks with a snowy top, drawn with the same dual grid and `RSW` lookup as Rainbow Sky. Solid tiles are flipped by a hash of their spot so the ice shine doesn't repeat in a grid.
- **Ledges:** whole slabs, `ledge4.png` and `ledge3.png` (one ledge here is 3 tiles). Other lengths, and moving platforms if the level ever gets any, use `spLedge`.
- **Background:** `back.png` (blue sky and clouds, parallax 0.05) and `middle.png` (snowy peaks, parallax 0.15), both 2× with every other copy mirrored, under a cool-blue tint so the pale ledges stand out.
- **Code:** `SP`, `useSP`, `spLedge`, `drawTilesSP`, `drawBgSP`. The icy water in the pits still comes from the Snow Pack (`SN.t93`, `SN.t95`). If any image fails to load, the Tio Aimar scenery (`SN`, `sprites/snow/`) is used, then the drawn one.
- **Unchanged:** the falling snow, the icy water, the spring, the slippery ice, layout, stars and hitboxes. The PixelLab originals and spare takes are in `_assets/snow-px/`.

**Rainbow Sky** uses PixelLab art in `sprites/rainbow/` (see ART.md):
- **Ground and ledges:** `tiles.png`, a 32 px Wang tileset (cloud vs open sky) drawn as a "dual grid": each tile sits between four cell centres and is picked from them (`RSW`, index NW·8 + NE·4 + SW·2 + SE, 1 = cloud, where `#` and `=` both count as cloud). So ledges are one-cell-thick cloud strips from the same tiles, and the cloud lines up with the same cells as before.
- **Pits** fade to the sky's pink so the far cloud banks don't look like ground.
- **Background:** `back.png` (sky, rainbow and stars, 2×, parallax 0.05) and `middle.png` (cloud banks, 2×, parallax 0.25, every other copy mirrored so there's no seam, 80% opacity, set low).
- **Code:** `RS`, `useRS`, `drawTilesRS`, `drawBgRS`. If any of the 3 images fails to load, the old drawn sky, clouds and rainbow come back.
- **Unchanged:** the layout, stars, springs, unlock rule and hitboxes.

## Sword
In 2.0, Tanner has his sword from the start. `SAVE.sword` is forced to true, there's no sword-in-the-stone pickup in Level 1, and the sword button shows from the beginning. The Level 1 intro text says so.

## World map
The map is built from PixelLab tiles in `sprites/overworld/map-tiles.png`, packed by `tools/build-map-tiles.py` from the tilesets and decorations saved in `_assets/overworld/` (the sheet layout is written at the top of the script and next to `OW` in the code).
- **Tiles:** five 32 px Wang tilesets (water, dirt road, snow, red volcanic rock, gray stone), each against the same grass, plus mirrored copies of each plain tile so big patches don't show a repeating grid. Decorations are 64×64: tree, bush, rocks, flowers.
- **Grid:** 32 px cells drawn at 1× (2× when the screen's short side is 720 px or more), image smoothing off, so the tile pixels are the same size as the landmark pixels. `owGrid()` sizes the grid to the screen, so it fits portrait and landscape.
- **Level spots:** the same `NODES_L`/`NODES_P` positions as before, snapped to the middle of a cell and kept off the shore. Taps, arrow keys, locks, star counts and the PLAY panel are unchanged.
- **Island:** sea around the edge, rounded corners and a few bays (picked in 2×2 blocks). Two smoothing passes turn lone cells back to grass and fill notches, so the sea and the ground patches look rounded.
- **Road:** each section has one bend: it runs sideways along the lower spot's row, then straight up into the higher spot from below, so it never crosses a landmark. Tanner walks along it (`owAlong`). The road is its own layer with its grass cut away, so it can cross snow and rock. The dotted line to Rainbow Sky is still drawn on top.
- **Edges:** "dual grid" autotiling: each tile sits between four cell centres and is picked from their four grounds (column = NW·8 + NE·4 + SW·2 + SE).
- **Worlds:** dirt clearings under Sunny Meadow, Whispering Woods and Goblin Castle, gray stone under Crystal Caves, snow under Frosty Peaks and volcanic rock under Volcano Valley. Two different grounds never touch (the weaker turns to grass), because each tileset only joins grass to one other ground.
- **Decorations:** on 2×2 cells of plain grass, never on the road, on a level spot, next to it, or under its landmark. Each world has its own mix (`OW_DECO`, `OW_DENS`). A phone map only has room for a few.
- **Same every time:** bays, patch edges, decorations and tile mirroring come from a hash of the cell position, not `Math.random`, so the map looks the same on every load at a given screen size.
- **Speed:** the finished map is drawn once into an off-screen canvas and rebuilt only when the screen size changes or Rainbow Sky opens. The water doesn't animate.
- **Landmarks:** PixelLab sprites, see **Map landmarks** below. They're drawn at the map's scale (1× or 2×).
- **Fallback:** if `map-tiles.png` doesn't load, the old drawn map (gradient sea, rounded island, curved road) is used.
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
Already done: 2.0 is on GitHub and in `README.md`; all the characters (Tanner, Caroline, goblin, bat, Goblin King); the stars, hearts, key, flags, cage and throne; the world map; and the scenery for all six worlds and Rainbow Sky (Frosty Peaks, Volcano Valley and Rainbow Sky in PixelLab art).

1. **Spring** (`sprites/spring.png`): normal and squished frames, for Frosty Peaks. Still code-drawn.
2. **Fireball** (`sprites/fireball.png`): going up and coming down, for Volcano Valley. Still code-drawn.
3. Each new sprite follows the same pattern as Tanner: a `sprites/<name>.png`, a config like `TSPR`, and the code-drawn version as the fallback. Make them in PixelLab (Endesga 32) so they match the rest. Once both are in, remove "The spring and the fireballs are still on the way" from `README.md`.

## Art guide
See `ART.md` for the style rules, PixelLab settings, ready-to-paste prompts and the status of every piece of art.

## Who plays
My son Tanner (9) and daughter Caroline (3), mostly on phones and tablets. Keep it kid-friendly: enemies get "bopped," not killed.
