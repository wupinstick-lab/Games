"""Builds sprites/overworld/overworld.png for the 2.0 world map.

Source: "16x16 Puny World Tileset" by Shade (CC0),
https://opengameart.org/content/16x16-puny-world-tileset
Download punyworld-overworld-tileset.png into _assets/punyworld/ (never committed),
then run:  python -I tools/build-overworld.py <path to punyworld png> sprites/overworld/overworld.png

The output is a 16 px grid, 10 cells wide. Layout (row: contents):
  0-6   ground sets: dirt, sand, snow, rock, ash, stone, candy.
        Cells 0-8 are the 3x3 blob (row by row), cell 9 is the inner-corner tile.
  7-10  water frames 0-3, same 3x3 + inner layout (water inside a sand rim).
  11    grass: 9 variants (cell 0 plain).
  12    rock, stones, fruit tree, round tree, teal tree, stump, red fruit tree, olive tree, pine, pine 2
  13    palm, palm 2, palm 3, snowy pine, snowy pine 2, ash rock, gray rock, small pine, small pine 2, snowy round tree
  14-16 forest blob (3x3 cells) at cells 0-2, light forest at 3-5, snowy forest at 6-8
"""
import sys, random
from PIL import Image

SRC = Image.open(sys.argv[1]).convert('RGBA')
OUT = sys.argv[2]
T = 16
atlas = Image.new('RGBA', (10 * T, 17 * T), (0, 0, 0, 0))

def tile(c, r):
    return SRC.crop((c * T, r * T, c * T + T, r * T + T))

def put(im, c, r):
    atlas.paste(im, (c * T, r * T))

GRASS = (133, 166, 67)
DIRT = (196, 178, 83)

def recolor_ground(im, target, speck=None, seed=0):
    """Swap the dirt in a dirt-on-grass tile for another ground colour.
    Pixels between grass and dirt (the fuzzy edge) are blended by how dirt-like they are."""
    im = im.copy(); px = im.load(); rnd = random.Random(seed)
    for y in range(T):
        for x in range(T):
            r, g, b, a = px[x, y]
            t = max(0.0, min(1.0, (r - GRASS[0]) / (DIRT[0] - GRASS[0])))
            if t <= 0: continue
            k = [r / DIRT[0], g / DIRT[1], b / DIRT[2]]
            m = (k[0] + k[1] + k[2]) / 3
            nc = [min(255, target[i] * m) for i in range(3)]
            out = [round(px[x, y][i] * (1 - t) + nc[i] * t) for i in range(3)]
            if speck and t > .95 and 2 <= x <= 13 and 2 <= y <= 13 and rnd.random() < speck[0]:
                out = list(speck[1] if rnd.random() < .6 else speck[2])
            px[x, y] = (*out, a)
    return im

SETS = [
    ('dirt', None, None),
    ('sand', (201, 178, 102), None),
    ('snow', (236, 243, 250), (.05, (206, 220, 236), (255, 255, 255))),
    ('rock', (150, 134, 118), (.09, (120, 104, 92), (176, 162, 146))),
    ('ash', (94, 72, 70), (.08, (70, 52, 52), (150, 76, 52))),
    ('stone', (160, 164, 176), (.10, (126, 130, 144), (190, 194, 204))),
    ('candy', (250, 204, 226), (.05, (255, 236, 246), (226, 176, 214))),
]
BLOB = [(10 + i % 3, i // 3) for i in range(9)]  # clean 3x3 dirt blob
for row, (name, col, speck) in enumerate(SETS):
    for i, (c, r) in enumerate(BLOB + [(5, 1)]):
        im = tile(c, r)
        if col: im = recolor_ground(im, col, speck, seed=row * 100 + i)
        put(im, i, row)

# water: 3x3 water-in-sand blob at (12..14, 10..12), 4 frames 3 rows apart;
# inner corners are 4 tiles at (15..16, 10..11), frames 2 rows apart
for f in range(4):
    for i in range(9):
        put(tile(12 + i % 3, 10 + 3 * f + i // 3), i, 7 + f)
    inner = Image.new('RGBA', (T, T))
    for qx in range(2):
        for qy in range(2):
            q = tile(15 + qx, 10 + 2 * f + qy).crop((qx * 8, qy * 8, qx * 8 + 8, qy * 8 + 8))
            inner.paste(q, (qx * 8, qy * 8))
    put(inner, 9, 7 + f)

for i in range(9):
    put(tile(i % 3, i // 3), i, 11)

def snowy(im):
    """Dust the top-lit leaves of a tree with snow."""
    im = im.copy(); px = im.load(); w, h = im.size
    for x in range(w):
        seen = 0
        for y in range(h):
            r, g, b, a = px[x, y]
            if a < 200: continue
            if g > r and g > b and seen < 3:
                lum = (r + g + b) / 3
                px[x, y] = (236, 243, 250, a) if lum > 95 or seen == 0 else (196, 214, 232, a)
                seen += 1
            elif g > r and g > b:
                if (r + g + b) / 3 > 120: px[x, y] = (214, 228, 240, a)
    return im

def shade(im, mul, add=(0, 0, 0)):
    im = im.copy(); px = im.load()
    for y in range(T):
        for x in range(T):
            r, g, b, a = px[x, y]
            if a < 200: continue
            px[x, y] = tuple(max(0, min(255, round(v * m + d))) for v, m, d in zip((r, g, b), mul, add)) + (a,)
    return im

singles = [(0, 26), (1, 26), (2, 26), (3, 26), (0, 27), (1, 27), (2, 27), (3, 27), (0, 29), (0, 30)]
for i, (c, r) in enumerate(singles):
    put(tile(c, r), i, 12)
rock = tile(0, 26)
row13 = [tile(2, 28), tile(3, 28), tile(0, 31), snowy(tile(0, 29)), snowy(tile(0, 30)),
         shade(rock, (.62, .5, .5)), shade(rock, (.85, .85, .95), (0, 0, 14)),
         tile(8, 7), tile(8, 8), snowy(tile(0, 27))]
for i, im in enumerate(row13):
    put(im, i, 13)
forest = SRC.crop((0, 7 * T, 3 * T, 10 * T))
atlas.paste(forest, (0, 14 * T))
atlas.paste(SRC.crop((9 * T, 7 * T, 12 * T, 10 * T)), (3 * T, 14 * T))
atlas.paste(snowy(forest), (6 * T, 14 * T))

atlas.save(OUT)
print('saved', OUT, atlas.size)
