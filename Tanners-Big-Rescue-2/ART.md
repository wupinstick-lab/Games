# Tanner's Big Rescue 2.0: art guide

The style rules, PixelLab settings, prompts and status for every piece of art in 2.0. Update the status column as art is made.

## Style rules
- **Look:** bright, friendly pixel art for kids (9 and 3). Cute and silly, never scary.
- **Palette:** **Endesga 32** for everything made in PixelLab. If something comes out off-palette (for example, from v3), snap it to Endesga 32 before it goes in the game.
- **Style image:** use **Tanner's sprite** as the style image for every new character and item, so they all match.
- **Direction:** characters that move face **east** (right), and the game mirrors them to face left. Characters that stay in one place, like Caroline, can face the viewer (south).
- **Background:** always transparent PNG.
- **Scale:** the game uses 32 px tiles. Tanner's 64 px character appears about 47 px tall.

## PixelLab settings

| What | Tool | Mode | Size | Export |
|---|---|---|---|---|
| Characters | Character creator, "Create from text", **Humanoid** (or Custom for animals/blobs) | **Pro** | 64×64 for main characters, 48×48 for small enemies | Spritesheet (PNG + JSON) |
| Items (star, heart, key, flags) | **Create** tool | **Pro Flash** (Pro if no palette option) | 32×32 | Spritesheet (PNG + JSON), or a single PNG if still |
| Tilesets | **Tileset generator** | Pro | 16×16 or 32×32 tiles | PNG |

Animations use **Templates** where one fits (Walking, Running, Jumping, Idle, Taking Punch). Use **Custom** for anything else. Keep animations **in place**, with no forward movement.

## Status

### Characters

| Art | Status | File | Notes |
|---|---|---|---|
| Tanner | ✅ Done | `sprites/tanner.png` | Idle 4, slash 9, run 8, hurt 6, jump 8 (96 px cells) |
| Goblin | ✅ Done | `sprites/goblin.png` | Walk 6, bopped 9 (64 px cells). Also used for the Goblin King's minions |
| Bat | ✅ Done | `sprites/bat.png` | From **SunnyLand Enemies 1** by ansimuz (CC0), not PixelLab. 3 flight frames of 53×57, facing right. When bopped, the code spins, shrinks and fades it |
| Caroline | ✅ Done | `sprites/caroline.png` | **Faces the viewer (south)**, since she never walks. Row 1 is a worried idle (in the cage), row 2 is a happy cheer and hop (key found, rescued, bonus). 84 px cells |
| Goblin King | ✅ Done | `sprites/goblin-king.png` | PixelLab Pro, 96 px canvas, goblin sprite as style image, Endesga 32. 112 px cells: walk 5 (played forward and back), attack 7 (stomp, used for the intro roar; frame 3 for jumps), hurt 7 (custom "ouch" flinch), defeated 9 (sits down). Dizzy stars and the key on his belt are drawn in code. Spare takes and all 8 rotations are in `_assets/goblin-king/` |

### Items

| Art | Status | File | Notes |
|---|---|---|---|
| Star | ✅ Done | `sprites/star.png` | Still frame plus 9-frame spin (32 px cells) |
| Heart | ✅ Done | `sprites/heart.png` | Still frame for the HUD life hearts, plus a 9-frame beat for pickups (32 px cells) |
| Golden key | ✅ Done | `sprites/key.png` | PixelLab Pro Flash, one upright 32×32 frame, Endesga 32. The star was the style image, because Tanner's sprite doesn't fit a 32×32 canvas. Shown upright as the pickup, and turned on its side on the HUD and the Goblin King's belt |
| Checkpoint flag | ✅ Done | `sprites/flag-check-gray.png`, `sprites/flag-check-green.png` | PixelLab, 64 px cells: row 0 still, row 1 a 9-frame wave. Gray before Tanner reaches it, green after. Drawn at 3× (about 108 px tall) in every level |
| Goal flag | ✅ Done | `sprites/flag-goal.png` | PixelLab, 96 px cells: row 0 still, row 1 a 9-frame wave. White pole, gold ball, red flag with a gold star on a stone base. Drawn at 3× (about 165 px tall) at the end of levels 1–5 (Goblin Castle ends at the cage, Rainbow Sky at the giant star) |
| Goblin King's throne | ✅ Done | `sprites/throne.png` | PixelLab, one 128×128 frame: the normal (still) state, cropped from row 0 of the export in `_assets/throne/` (row 1 there is an unused 9-frame gem glow). Golden frame with three gold balls, red cushion, green gem, goblin-face armrests, purple carpet step. Drawn at scale 1.15 behind Tanner and the King, in the old drawn throne's spot |
| Spring | ⬜ To do | `sprites/spring.png` | Normal and squished. Option: the mushroom spring from **Sunny Land Add-On** (big and small versions) |
| Fireball | ⬜ To do | `sprites/fireball.png` | Volcano Valley; going up and coming down. Option: `fireball` (5 frames) and `fireball-hit` from **Sunnyland Winter Forest** |
| Cage | ✅ Done | `sprites/cage.png` | PixelLab, two 128×128 cells: closed (gold padlock) and open (door swung out). Iron birdcage with a dome and ring on a wooden base, transparent between the bars. No animation, so no padlock glint. Drawn at 1.25×, about the size of the old drawn cage. The original downloads are in `_assets/cage/` |

### Worlds (tiles and backgrounds)

| World | Status | Source | Notes |
|---|---|---|---|
| Sunny Meadow | ✅ Done | **Sunny Land** by ansimuz (CC0) | `sprites/sunnyland/`: tileset, back, middle, spikes |
| Whispering Woods | ✅ Done | **Forest of Illusion** (ansimuz, CC0) | `sprites/forest/`: tiles, back, middle (Sunny Land spikes). The pack has no ledge or pit-edge pieces, so ledges use the grass strip, pit sides get a dark edge, and pits are shaded dark. The background is dimmed slightly and set low so its red mushrooms don't look like pickups |
| Crystal Caves | ✅ Done | **Super Pixel Cave**, style A (unTied Games, free with credit) | `sprites/cave/tiles.png` is the pack's style A spritesheet: orange and pink rock ground and ledges (moving platforms too), and three purple background layers with glowing hollows, scaled to fill the screen. Sunny Land spikes. Pits are shaded dark |
| Frosty Peaks | ✅ Done | PixelLab (Pro sidescroller tileset, 32×32, and Pro images), all Endesga 32 | `sprites/snow-px/`: `tiles.png`, a 16-piece Wang tileset of pale ice blocks with cyan cracks under a snowy top with icicles (made with a custom style image: the map's mountain landmark plus a hand-drawn ice swatch; take C of the second try). `ledge4.png` and `ledge3.png`, whole snow-topped ice slabs with small icicles for the 4-tile and 3-tile ledges (candidate l3-7, widened or narrowed by a strip to fit exactly; they would also be used for moving platforms, but this level has none). `back.png`, a bright blue sky with puffy clouds, and `middle.png`, a row of snowy peaks, both 316×212, under a light cool-blue tint so the pale ledges stand out. No near layer. Chosen over the Tio Aimar art after a side-by-side test in Dec 2026. The falling snow, the icy water in the pits (from the Snow Pack), the spring and the slippery ice stay. Sunny Land spikes. PixelLab originals and spare takes are in `_assets/snow-px/`. **Backup:** the **2D Platformer Snow Pack** (Tio Aimar, OpenGameArt, CC0) in `sprites/snow/` is still used if the PixelLab images fail to load. It replaced the earlier **Sunnyland Winter Forest** dusk scenery, which was removed from the game (the pack is still in `_assets`) |
| Volcano Valley | ✅ Done | PixelLab (Pro sidescroller tileset, 32×32, and Pro images), all Endesga 32 | `sprites/volcano-px/`: `tiles.png`, a 16-piece Wang tileset of dark cobbled rock with glowing orange cracks and a crusty red top (made with the map's volcano landmark, cropped to its rock, as the style image; snapped to Endesga 32). `ledge4.png` and `ledge3.png`, whole cobbled slabs for the 4-tile ledges and the 3-tile moving platforms (candidate l4-1 with the ground as the style image, widened or narrowed by a strip of cobbles to fit exactly). `back.png`, a red-to-orange sunset sky with ash puffs, and `middle.png`, a row of cute distant volcanoes with smoke (made with the landmark as a reference), both 316×212. A near layer of rock spires was made but dropped as too busy. Chosen over the Tio Aimar art after a side-by-side test in Dec 2026. Cost 65 generations. The game's own lava, fireballs and embers stay. Sunny Land spikes. **Backup:** the **2D Platformer Volcano Pack 1.1** (Tio Aimar, OpenGameArt, CC0) in `sprites/volcano/` is still used if the PixelLab images fail to load |
| Goblin Castle | ✅ Done | **Fort of Illusion** (ansimuz, CC0) | `sprites/fort/`: tileset (stone ground block and stone slab ledges), back (night sky), mountains, tower (`front.png` in the pack), plus Sunny Land spikes. Pits are shaded dark, and the tower is faded so it doesn't look like something to stand on. Not used yet: banner, doors, window, flag props |
| Rainbow Sky (bonus) | ✅ Done | PixelLab (Pro sidescroller tileset, 32×32, and Pro images) | `sprites/rainbow/`: `tiles.png`, a 16-piece Wang tileset of fluffy cloud with a puffy white top and lavender underneath (the second take, made with the rainbow-cloud landmark as the style image; the first, with Tanner as style image, came out salmon pink). Ledges are built from the same tiles, one cell thick. `back.png`, a pastel blue-to-pink sky with a big rainbow and faint stars (PixelLab cut the rainbow off at the right, so its left half was mirrored and plain sky added on both sides, 512×212). `middle.png`, distant cloud banks with little rainbows (316×212), set low and 20% see-through. **Not snapped to Endesga 32**: snapping turned the cloud gray, so the PixelLab colours were kept on purpose. No hazard art, since the level has no spikes. Cost 50 generations in all |
| World map | ✅ Done | PixelLab tilesets (Pro, 32×32, high top-down) and Pro Flash decorations, all snapped to Endesga 32 | `sprites/overworld/map-tiles.png`, packed by `tools/build-map-tiles.py` from `_assets/overworld/32px/` and `_assets/overworld/decorations-64/`: five Wang tilesets that share one grass tile (bright-blue water with a sandy bank, dirt road, snow, dark volcanic rock with glowing cracks, gray stone), made with a strip of all seven landmarks as the style image, plus four 64×64 decorations (round tree, berry bush, boulders, flower patch) made with a pine-trees landmark frame as the style image. The water was recolored from dark teal to Endesga blues. It replaced an earlier map built from the Puny World tileset, whose files were deleted in Dec 2026. The landmarks over each spot are PixelLab sprites (see **Map landmarks** below) |

### Map landmarks

All 7 come from PixelLab: **Pro Flash** object, 64×64, one direction, high top-down view, transparent, **Endesga 32**, with the cottage as the style image (copying its colors, outline, detail and shading). Each animation is a v3 `animate_object` loop, snapped to Endesga 32 afterwards. Each sheet has 64 px cells: row 0 is the still frame, row 1 the loop. The originals (base PNGs, raw frames, spare takes) are in `_assets/landmarks/<name>/`.

| Landmark | Level | Status | File | Animation |
|---|---|---|---|---|
| Cottage | Sunny Meadow | ✅ Done | `sprites/landmarks/cottage.png` | 7 frames: smoke puffs rise from the chimney. PixelLab drew the smoke beside the house, so it was moved onto the chimney by hand and the cells were made 64×84 (20 empty rows on top) to give it room. The original is `cottage-v1-sheet.png` in `_assets` |
| Pine trees | Whispering Woods | ✅ Done | `sprites/landmarks/pine-trees.png` | 5 frames: the trees sway (played forward then back) |
| Cave | Crystal Caves | ✅ Done | `sprites/landmarks/cave.png` | 7 frames: the crystals glow and twinkle |
| Mountain | Frosty Peaks | ✅ Done | `sprites/landmarks/mountain.png` | 7 frames: snowflakes drift down around the peak (second take; the first is `mountain-v1-sheet.png` in `_assets`) |
| Volcano | Volcano Valley | ✅ Done | `sprites/landmarks/volcano.png` | 7 frames: smoke puffs rise and the lava bubbles |
| Castle | Goblin Castle | ✅ Done | `sprites/landmarks/castle.png` | 7 frames: the green flag waves |
| Rainbow cloud | Rainbow Sky | ✅ Done | `sprites/landmarks/rainbow-cloud.png` | 7 frames: the rainbow shimmers and the sparkles twinkle; the cloud's face changes expression (kept on purpose). Second take; the first is `rainbow-cloud-v1-sheet.png` in `_assets` |

## Asset packs in `_assets`

All 13 ansimuz packs are on my PC in `_assets/` (never committed). Copy only the images a game uses into `sprites/`.

| Pack | License | What's useful |
|---|---|---|
| Sunny Land | CC0 | In use for Sunny Meadow. Also: props (bush, palm, pine, crate, sign, houses), gem and cherry items, `enemy-death` puff and `item-feedback` sparkle, opossum, frog, eagle. Skip `skulls.png` and `spike-skull.png` |
| Sunny Land Add-On | CC0 | Mushroom spring (big, small), eagle dive and hurt, piranha plant that shoots seed balls, slug (hurt, stunned, and a "Poo Goo" attack: your call) |
| SunnyLand Enemies 1 | CC0 | Bat (in use; also 4 "hanging" frames), bear, bunny, pig |
| Enemies Pack | CC0 | Slime and beetle (good for Crystal Caves), dino, dog, vulture |
| SunnyLand Forest | CC0 | Woods tiles and layers, props (mushrooms, tree, vine, house), bee, slug, piranha plant, chest (could hold the castle key), star, carrot, `enemy-death`, HUD |
| Sunny Land Woods | CC0 | Giant tree-trunk tiles, branches, cloud/mountain/tree layers, ant, gator, grasshopper, acorn, `enemy-death`. Its demo has jump, hurt, item and bop sounds (OGG) |
| Forest of Illusion | CC0 | Bright green forest tiles and layers |
| Tall Forest | CC0 | Dark green forest tiles and layers, moss, plant and rock props |
| Jungle Ruins | CC0 | Jungle tiles and layers with a stone ruin. Spare, could become a new world |
| Magical Road | Free use, change and share, credit not required (older text license, same terms) | Pine forest tiles and layers, cloudy sky. Spare |
| Sunnyland Winter Forest | CC0 | Snow tiles, mountains, sky, snowy pines and fences, owl, fox, yeti (small purple furball with teeth), fireball and fireball-hit, `enemy-death` |
| Fort of Illusion | CC0 | Castle tiles, mountains, banner, flag, window, open and closed doors |
| SunnyLand Music | CC0 | 17 OGG music tracks. Optional, since the game makes its own music in code |

**Effects in use (✅):** Sunny Land's `enemy-death` puff is `sprites/sunnyland/bop-puff.png`. Bats puff away as soon as they're bopped, and goblins puff as their dizzy animation ends. Sunny Land's `item-feedback` sparkle is `sprites/sunnyland/star-sparkle.png`, shown when a star is collected. The config is `FX`; if an image fails to load, the old particle bursts still show.

## Prompts

All prompts assume the settings above: Pro, Endesga 32, Tanner as the style image, facing east, transparent background.

### Bat (Custom, 48×48)
```
A small, cute purple cave bat for a kids' game. Round fuzzy body, big round shiny eyes, two tiny fangs, small pointy ears, and wide leathery wings. Friendly and silly, not scary.
```
- **Fly:** "The bat flaps its wings up and down while hovering in place. 6 frames."
- **Bopped:** "The bat gets bonked and spins with dizzy swirl eyes and little stars above its head, then puffs away. In place, 6 frames."

### Caroline (Humanoid, 64×64)
```
A cute 3-year-old girl with light brown hair in two little pigtails with a pink bow, wearing a light blue dress with a white collar and white shoes. Big eyes and rosy cheeks, small and toddler-sized.
```
- **Idle (scared):** "Caroline stands holding her hands together, looking a little worried, gently swaying. In place, 4 frames."
- **Happy hop:** "Caroline jumps up and down happily with her arms raised, cheering. In place, 6 frames."

### Goblin King (Humanoid, 64×64 or larger)
```
The Goblin King, a big chubby green goblin boss for a kids' game. Wears a lopsided golden crown, a royal purple cape with white fur trim, and a brown belt with a big gold buckle. Large pointy ears, bushy eyebrows, a grumpy-silly face with two big teeth. Funny and cartoonish, not scary.
```
- **Walk:** the Walking template
- **Attack:** "The Goblin King stomps the ground angrily with both feet, his crown bouncing. In place, 6 frames."
- **Hurt:** the Taking Punch template
- **Defeated:** "The Goblin King gets dizzy, his crown spins off his head, and he sits down with swirly eyes. In place, 8 frames."

### Heart (Create, 32×32)
```
A shiny red heart pickup for a 2D platformer game. Plump, rounded heart shape, bright red with a lighter pink highlight on the top-left, a darker red edge on the bottom-right, a small white sparkle glint, and a thin dark outline. Centered, front view, transparent background.
```
- **Animation (optional):** "The heart gently beats, swelling slightly bigger and then shrinking back, with a small sparkle twinkling. In place, 6 frames."

### Golden key (Create, 32×32)
```
A shiny golden key for a 2D platformer game. Round ornate bow with a hole in the middle, a short shaft with two teeth, bright gold with a light highlight and darker gold edges, a small white sparkle, thin dark outline. Centered, transparent background.
```

### Checkpoint flag (Create, 32×32; make two versions)
```
A small checkpoint flag on a thin wooden pole for a 2D platformer game, with a triangular cloth flag waving to the right. Thin dark outline, transparent background.
```
Make one with a **gray** flag (not reached yet) and one with a **green** flag (reached).

### Goal flag (Create, 32×64 if it allows; otherwise 32×32)
```
A tall goal flag on a white pole with a gold ball on top, with a big red triangular flag that has a small gold star on it, waving to the right. 2D platformer, thin dark outline, transparent background.
```

### Spring (Create, 32×32)
```
A bouncy red spring pad for a 2D platformer game: a red top plate on a silver coiled spring with a dark base. Thin dark outline, transparent background.
```
Make a second, **squished** version for when Tanner bounces on it.

### Fireball (Create, 32×32)
```
A cute bouncing fireball for a kids' platformer game: a round ball of orange and yellow fire with a flickering flame tail and two little dot eyes. Thin dark outline, transparent background.
```
- **Animation:** "The flames flicker and the tail wiggles. In place, 4 frames."

### Cage (Create, 64×64)
```
A round-topped iron birdcage-style cage for a 2D platformer game, dark gray bars with a gold padlock on the door, sitting on a small wooden base. Empty inside, thin dark outline, transparent background.
```
Make a second version with the **door swung open** and no padlock.

### Tilesets (Tileset generator)
Each world needs a **ground** tile with a top edge and plain fill below, plus a **floating ledge** piece.
- **Crystal Caves:** "dark blue-gray cave rock with glowing cyan and pink crystals poking out, a lighter rocky top edge"
- **Frosty Peaks:** "packed snow on top of light blue ice blocks, with small icicles hanging from the underside"
- **Volcano Valley:** "dark basalt rock with thin glowing orange cracks, a reddish-brown top edge"
- **Goblin Castle:** "gray stone castle bricks with dark mortar, a smooth stone top edge"
- **Rainbow Sky:** "fluffy white cloud platforms with soft pastel pink and lavender shading"

## Adding a new sprite to the game
1. Export from PixelLab as **Spritesheet (PNG + JSON)**.
2. Put the PNG in `Tanners-Big-Rescue-2/sprites/`, named as in the tables above.
3. In the code, add a small config like `TSPR`, `GOB` or `STAR`: cell size, the y of the feet in the cell, the x of the center, the scale, and which row holds each animation.
4. Keep the original code-drawn version as the **fallback** if the image fails to load.
5. **Don't change hitboxes**, so the level layouts keep working.
6. Test it in portrait and landscape, then mark it ✅ here.

## Licenses
- **PixelLab art:** generated with my PixelLab account. Don't use it to train other AI models.
- **ansimuz packs:** every pack in `_assets` is CC0 according to its `public-license.pdf`. Magical Road has only an older text license with the same terms: use, change and share freely, credit not required. No credit is required, but the README thanks ansimuz anyway. (Checked Dec 4, 2026, from the license files in the ZIPs, not the itch.io pages.)
- **2D Platformer Snow Pack** (Tio Aimar, https://opengameart.org/content/2d-platformer-snow-pack): CC0 according to `License.txt` in the ZIP; credit is optional. The ZIP is in `_assets` as `Tio Aimar Snow Pack.zip`. (Checked Dec 4, 2026.)
- **2D Platformer Volcano Pack 1.1** (Tio Aimar, https://opengameart.org/content/2d-platformer-volcano-pack-11): CC0 according to `License.txt` in the ZIP; credit is optional. The ZIP is in `_assets` as `Tio Aimar Volcano Pack 1.1.zip`. (Checked Dec 4, 2026.)
- **Super Pixel Cave** (unTied Games, https://untiedgames.itch.io/super-pixel-cave-tileset): free for any game, but the files may only be shared as part of a game, and the credits must name Will Tice. The README credit line covers this. License text: http://untiedgames.com/files/license.txt. The ZIP is in `_assets` as `super_pixel_cave.zip`. (Checked Dec 4, 2026, from `license.txt` in the ZIP.)
- **16x16 Puny World Tileset** (used by an earlier version of the map; its files were removed from the game in Dec 2026) (Shade, https://opengameart.org/content/16x16-puny-world-tileset): CC0 according to the OpenGameArt page and the author's note on it (use it commercially or not, change it however you like, no credit needed). The original PNG is in `_assets/punyworld/`. (Checked Dec 5, 2026.) Two other overworld packs were looked at and not used: Super Retro World's free Overworld Pack (credit required, no sharing the files, and no use in "AI projects") and ansimuz's Overworld (`_assets/Overworld Files.zip`).
