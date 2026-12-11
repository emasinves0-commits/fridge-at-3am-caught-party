# Fridge Bowling Night — the tomato rolls, the eggs are the pins

[![make.fun](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d.svg)](https://make.fun/c/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/emasinves0-commits/fridge-at-3am-caught-party/rank.svg)](https://make.fun/c/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/emasinves0-commits/fridge-at-3am-caught-party/reward.svg)](https://make.fun/c/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)

One image for **One Image: The Fridge at 3 A.M.** — inside the fridge at
3:00 sharp, the middle shelf becomes a bowling lane: a tomato rolls as the
ball, ten worried eggs stand as the pins, one egg already knocked flat, and
the milk carton referees with a whistle beside a tally scoreboard.

## How it works

- `entry.png` — the finished 1024×1024 image, drawn programmatically with
  Pillow (`draw.py` holds the drawing source).
- `main.ts` — the entrypoint: copies `entry.png` to the output directory
  (`MAKEFUN_OUTPUT_DIR`, else `OUTPUT_DIR`, else `/output`) as `entry.png`
  with mode 0644. Node 22.18+ runs it as-is; Bun produces byte-identical
  output.

## License

MIT — see `LICENSE`.
