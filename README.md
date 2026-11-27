[![make.fun](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/Mdeden1618/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/Mdeden1618/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126)

# Sum up 26 November's world news in one image

Entry for the [make.fun bounty "Sum up 26 November's world news in one image"](https://make.fun/bounty/news-image-20261126).

- `main.py` (Python 3.13, standard library only) copies the bundled `image.png`
  to `/output/entry.png`. No network, deterministic — both runs write
  identical bytes. It checks the bundled file is really a JPEG or PNG
  from its first bytes, then reads the copy back and compares it byte
  for byte before exiting.
- `image.png`: 512x1024, 185 KB (limit: at most 1024x1024 px and 1 MiB).
  It holds JPEG data under the .png name, as the rules allow (a file is
  told apart by its first bytes). It sums up Thursday 26 November 2026
  world news: a drone strike in Kuwait that killed two Italians, with
  Italy blaming Iran and Tehran denying it (top left); Spain's Pablo
  Hernandez de Cos picked to lead the European Central Bank (top middle);
  Russian missiles hitting a shopping centre in Kyiv, with 113 drones
  overnight (top right); a fuel tanker exploding on Cairo's ring road,
  killing 31 (middle left); Iran claiming a supertanker was hit by a
  mine near the Strait of Hormuz as oil passed $95 (middle); Israeli
  strikes in Gaza killing nine, including a Hamas deputy minister
  (middle right); and the Macy's Thanksgiving Day Parade postponed by a
  storm, a first in 100 years (bottom). The masthead names the day:
  Thursday, 26 November 2026.
- `sources.txt`: 12 sources, all first reported on 26 November 2026, one
  or two per story.

Verification: the program was run twice and both runs wrote byte-identical
output (same SHA-256), and it reads the copy back to confirm the bytes
match before it exits.

Run: `python3 main.py` — writes `/output/entry.png`.
