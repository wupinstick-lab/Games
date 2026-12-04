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
| Goblin King | ⬜ To do | `sprites/goblin-king.png` | Boss: idle/walk, attack, hurt, defeated |

### Items

| Art | Status | File | Notes |
|---|---|---|---|
| Star | ✅ Done | `sprites/star.png` | Still frame plus 9-frame spin (32 px cells) |
| Heart | ✅ Done | `sprites/heart.png` | Still frame for the HUD life hearts, plus a 9-frame beat for pickups (32 px cells) |
| Golden key | ⬜ To do | `sprites/key.png` | Castle cage key |
| Checkpoint flag | ⬜ To do | `sprites/flag-check.png` | Gray (not reached) and green (reached) |
| Goal flag | ⬜ To do | `sprites/flag-goal.png` | Red flag at the end of each level |
| Spring | ⬜ To do | `sprites/spring.png` | Normal and squished |
| Fireball | ⬜ To do | `sprites/fireball.png` | Volcano Valley; going up and coming down |
| Cage | ⬜ To do | `sprites/cage.png` | Closed and open |

### Worlds (tiles and backgrounds)

| World | Status | Source | Notes |
|---|---|---|---|
| Sunny Meadow | ✅ Done | **Sunny Land** by ansimuz (CC0) | `sprites/sunnyland/`: tileset, back, middle, spikes |
| Whispering Woods | ⬜ To do | **SunnyLand Forest** (ansimuz, CC0) | Download `Sunny-land-forest-files.zip` |
| Crystal Caves | ⬜ To do | PixelLab tileset generator | Dark rock, glowing crystals |
| Frosty Peaks | ⬜ To do | PixelLab tileset generator | Snow-topped ice blocks |
| Volcano Valley | ⬜ To do | PixelLab tileset generator | Dark basalt with glowing cracks, plus lava |
| Goblin Castle | ⬜ To do | **SunnyLand Fort of Illusion** (ansimuz) or PixelLab | Stone bricks; check the license on its page |
| Rainbow Sky (bonus) | ⬜ To do | PixelLab, or Sunny Land's sky | Fluffy cloud platforms |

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
- **Sunny Land, SunnyLand Forest and SunnyLand Enemies 1 (ansimuz):** CC0, so no credit is required. Thanks to ansimuz is still a nice touch for the README.
- **Fort of Illusion and other ansimuz packs:** check each pack's page for its license before using it.
