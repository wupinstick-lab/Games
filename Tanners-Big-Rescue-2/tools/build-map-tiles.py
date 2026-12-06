"""Pack the PixelLab world-map tiles into sprites/overworld/map-tiles.png for Tanner's Big Rescue 2.0.

Reads the Wang tilesets and decorations saved in _assets/overworld/ (on my PC only, never committed):
  32px/water-grass, grass-path, grass-snow, grass-rock, grass-gray-rock
      32 px tiles, PixelLab Pro tilesets, style image = the seven map landmarks, snapped to Endesga 32.
      All five share the exact same grass tile. The water uses the bright-blue recolour (water-grass-bluewater.png).
  decorations-64/tree, bush, rock, flowers
      64 px, PixelLab Pro Flash, style image = one pine-trees landmark frame, snapped to Endesga 32.

Sheet layout (608 x 224):
  rows 0-4 (32 px each): one Wang set per row, in SETS order below. Column = NW*8 + NE*4 + SW*2 + SE,
           where a corner bit is 1 when that corner is the set's OTHER terrain (water, dirt, snow, red rock,
           gray rock) and 0 when it is grass. Column 0 is therefore plain grass in every row, and column 15
           is plain water / dirt / snow / rock. Row 1 (the dirt road) has its grass cut away (transparent),
           because the game draws the road as a layer on top of the other ground.
           Columns 16-18: the plain tile (column 15) mirrored left-right, top-bottom, and both, so the game can
           mix them in and big patches don't show a repeating grid (the volcanic rock's cracks especially).
  row 5 (64 px, y = 160): decorations, in DECOR order below, 64 px apart.

Run from the repo root:  python Tanners-Big-Rescue-2/tools/build-map-tiles.py
"""
import json, os
from PIL import Image

SRC = "_assets/overworld"
OUT = "Tanners-Big-Rescue-2/sprites/overworld/map-tiles.png"
T = 32
# (folder, sheet file, which PixelLab terrain is grass)
SETS = [("water-grass", "water-grass-bluewater.png", "upper"), ("grass-path", "grass-path.png", "upper"),
        ("grass-snow", "grass-snow.png", "lower"), ("grass-rock", "grass-rock.png", "lower"),
        ("grass-gray-rock", "grass-gray-rock.png", "lower")]
DECOR = ["tree", "bush", "rock", "flowers"]

sheet = Image.new("RGBA", (19 * T, 5 * T + 64), (0, 0, 0, 0))
for row, (name, file, grass_is) in enumerate(SETS):
    folder = os.path.join(SRC, "32px", name)
    meta = json.load(open(os.path.join(folder, name + ".json")))
    img = Image.open(os.path.join(folder, file)).convert("RGBA")
    tiles = {}
    for t in meta["tileset_data"]["tiles"]:
        c, b = t["corners"], t["bounding_box"]
        bits = [c[k] != grass_is for k in ("NW", "NE", "SW", "SE")]
        col = bits[0] * 8 + bits[1] * 4 + bits[2] * 2 + bits[3]
        tiles.setdefault(col, img.crop((b["x"], b["y"], b["x"] + T, b["y"] + T)))
    assert len(tiles) == 16, f"{name}: only {len(tiles)} of 16 corner combinations"
    if name == "grass-path":
        # the road is drawn as its own layer over grass, snow or rock, so its grass is cut away: every pixel in
        # a colour the plain dirt tile never uses (greens, flower petals), then any lone pixel left behind
        dirt = {p[:3] for p in tiles[15].getdata()}
        for col, tile in tiles.items():
            px = tile.load()
            for y in range(T):
                for x in range(T):
                    if px[x, y][:3] not in dirt:
                        px[x, y] = (0, 0, 0, 0)
            for y in range(T):
                for x in range(T):
                    nb = [px[x + dx, y + dy][3] for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))
                          if 0 <= x + dx < T and 0 <= y + dy < T]
                    if px[x, y][3] and sum(1 for a in nb if a) <= 1:
                        px[x, y] = (0, 0, 0, 0)
    for col, tile in tiles.items():
        sheet.paste(tile, (col * T, row * T))
    full = tiles[15]
    for i, f in enumerate((Image.FLIP_LEFT_RIGHT, Image.FLIP_TOP_BOTTOM, Image.ROTATE_180)):
        sheet.paste(full.transpose(f), ((16 + i) * T, row * T))
for i, name in enumerate(DECOR):
    sheet.paste(Image.open(os.path.join(SRC, "decorations-64", name + ".png")).convert("RGBA"), (i * 64, 5 * T))

sheet.save(OUT)
print("wrote", OUT, sheet.size)
