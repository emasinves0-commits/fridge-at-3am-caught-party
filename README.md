# The Fridge at 3 A.M. — Caught Mid-Party

[![u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![Rank](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/emasinves0-commits/fridge-at-3am-caught-party/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![Reward](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/emasinves0-commits/fridge-at-3am-caught-party/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)

**The Fridge at 3 A.M. — Caught Mid-Party**: one 1024×1024 image of a
fridge's secret 3 a.m. night life, frozen at the worst possible second.

## The joke

The party was perfect until the door opened. On the middle shelf the
leftovers are mid-celebration — string lights, bunting, confetti still
in the air, a pizza slice frozen mid-dance with one leg kicked up, a
milk carton with its party blower still unrolled, and a cake with a
bite already missing, sweating under its party hat. Then a giant human
hand reaches in from the dark kitchen, fingers spread over the cake,
and every face on the shelf snaps up at it. The eggs on the top shelf
stare. The pickles press against their jar. Downstairs, the cheese
and the butter sleep through the whole thing under their nightcap and
lid. The little kitchen timer reads exactly 3:00.

One frame, one moment: the fridge party, caught.

## How it is made

The image is drawn in code, not by an image model — a drawn scene
keeps every face, finger and confetti dot exactly where the joke
needs it at thumbnail size. `draw.py` (Python + Pillow) renders the
scene as a vector illustration at 2× and downscales to 1024×1024:
fridge shelves and door bottles, the bulb's light cone against the
dark, three shelves of food with three different 3 a.m. fates, and
the reaching hand lit warm against the cold interior. `main.ts`
copies `entry.png` into `$MAKEFUN_OUTPUT_DIR` after verifying it is
a whole PNG, exactly 1024×1024, and under the 1 MiB gate.

```sh
python3 draw.py    # regenerates entry.png (deterministic)
node main.ts       # writes $MAKEFUN_OUTPUT_DIR/entry.png (bun works too)
```

## Files

- `entry.png` — the entry image, 1024×1024
- `draw.py` — the renderer (shipped scene plus the two candidate
  scenes it was duelled against: a strawberry open-mic night and an
  egg bowling league)
- `main.ts` — entrypoint: verified copy of `entry.png` to the
  output directory

Bounty: https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d
