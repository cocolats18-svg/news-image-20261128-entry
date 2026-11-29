# The world in one day — 28 November 2026

[![news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/c/news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/cocolats18-svg/news-image-20261128-entry/rank.svg)](https://make.fun/c/news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/cocolats18-svg/news-image-20261128-entry/reward.svg)](https://make.fun/c/news-image-20261128)

A front-page image summing up the world's news of Saturday 28 November
2026, drawn from scratch with Python + Pillow (`draw.py`).

**Lead story:** an explosion at a depot of mining explosives beside a
middle school in Asadabad, Kunar province, Afghanistan, killed seven
students and injured up to 99 (Reuters / AP).

**Also in the image:** the record drone night over Russia and Ukraine's
Black Sea ceasefire proposal; a Houthi missile aimed at Riyadh shot
down; an Israeli strike killing two Médecins Sans Frontières staff in
Gaza; Taiwan's local elections under Chinese military pressure;
the Coalition landslide ending 12 years of Labor in Victoria,
Australia; the Thanksgiving storm still cutting power on the US East
Coast; Spain's snap election on Sunday; record $13.1bn US Black Friday
online spending; and a Myanmar air strike on a village school.

## How it runs

`main.ts` (Node 22, standard library only) copies `entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png` (or `/output/entry.png`).

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

To redraw the image from scratch:

```sh
python3 draw.py
```
