# Games

Browser games made for my family. They run on phones, tablets and computers, with nothing to install.

## 🚀 Comet Dash

**Play:** https://wupinstick-lab.github.io/Games/Comet-Dash/

Steer your rocket through an asteroid field that keeps getting faster.

- **Gold stars:** +25 points, plus a coin for the Rocket Shop
- **Blue orbs:** a shield that blocks one hit
- **Green orbs:** a blaster that fires lasers automatically. Medium rocks take 2 hits, big rocks take 3, and big rocks split in two.

**Watch out for**
- **Comets:** a flashing **!** at the side of the screen warns that a comet is about to streak straight across. Dodge up or down.
- **Space junk:** old satellites drift down in wobbly curves. Two blaster hits break one (+20).
- **UFOs:** a flying saucer hovers near the top and drops slow green laser bolts. Three blaster hits knock it out (+50).

New hazards start showing up after the first half minute or so, and later in Easy mode.

**Two modes**
- **Easy:** slower, smaller rocks, more stars and power-ups, and 3 hearts. Great for little pilots.
- **Normal:** one hit and you're out, and the field speeds up fast.

**High scores**
- Easy and Normal each keep a **top 5 list with initials**. Type your initials after a high score; the game remembers the last ones used.
- The **High scores** button on the start screen shows both lists.
- The lists are **shared across every device** that plays, so a score on one tablet shows up on all of them. Scores are kept in a Google Sheet. With no internet, a new score is saved on the device and uploads once it's back online.

**Rocket Shop**

Every star you collect adds a coin to your bank, in either mode. Spend coins in the **Shop**:

| Rockets | Trails | Upgrades (3 levels each) |
|---|---|---|
| Classic Red (free) | Flame (free) | Longer Shield (up to 14 s) |
| Ice Blue ★20 | Rainbow ★30 | Longer Blaster (up to 16 s) |
| Lime Zoom ★40 | Sparkles ★50 | Star Magnet (pulls stars toward you) |
| Pink Comet ★50 | Bubbles ★70 | |
| Golden Star ★80 | | |
| Space Shark ★140 | | |
| Flying Saucer ★220 | | |

Anything you've bought can be switched back and forth for free. Every rocket has the same hit size.

**Controls**
- Phone or tablet: drag anywhere on the screen to steer.
- Computer: arrow keys or WASD to steer, P to pause, Enter to play again.

## 🦸 Tanner's Big Rescue

**Play:** https://wupinstick-lab.github.io/Games/Tanners-Big-Rescue/

The Goblin King has taken Caroline to his castle. Help her brave big brother Tanner run, jump and bop goblins across a world map of six levels to bring her home:

1. **Sunny Meadow**
2. **Whispering Woods:** bats swoop between the trees.
3. **Crystal Caves:** ride moving platforms across deep pits.
4. **Frosty Peaks:** slippery ice and a bouncy spring.
5. **Volcano Valley:** lava pits with leaping fireballs.
6. **Goblin Castle:** face the Goblin King in his throne room! Bop him on the head three times to win the golden key and unlock Caroline's cage.

A magic **sword** is stuck in a stone at the start of Sunny Meadow. Pull it out to keep it for the whole adventure; one swing bops goblins and bats and swats fireballs back into the lava.

Clear a level to unlock the next one on the map. Your best star count for each level is saved, so you can replay any level to find stars you missed. Collect every star in all six levels to open the secret **Rainbow Sky** bonus level.

**Controls**
- Phone or tablet: ◀ ▶ buttons to run, **JUMP** to jump. On the map, tap a level, then tap **PLAY** or press JUMP.
- Phone or tablet: once you have the sword, a gold **sword** button appears next to JUMP.
- Computer: arrow keys or A/D to run, Space or W to jump. On the map, use ◀ ▶ to move and Space to play.
- Computer: X, J, K or Shift swings the sword.
- Hold jump to leap higher.
- The map button at the top right takes you back to the map during a level.

## Tips

- **Play like an app:** open a game link on a phone or tablet and choose **Share → Add to Home Screen**.
- **Sound:** use the ♪ (music) and speaker (sound effects) buttons to turn audio on or off. On an iPhone, the ring/silent switch has to be on ring to hear sound.
- **Saved progress:** Comet Dash high scores are shared. Coins and Rocket Shop items, level progress, the sword, sound settings and the unlocked bonus level are saved separately on each device and in each browser.

## Folder layout

```
Games/
├── Comet-Dash/
│   └── index.html
├── Tanners-Big-Rescue/
│   └── index.html
└── README.md
```

To update a game, upload a new `index.html` into its folder. The site updates within a minute or two.
