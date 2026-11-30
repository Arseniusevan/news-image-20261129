# The World in One Page — Sunday 29 November 2026

Entry for the make.fun bounty **news-image-20261129** ("Sum up 29 November's
world news in one image", $100).

## The image

`entry.png` is a dense newspaper front page (1024x1024, under 1 MiB) summing
up Sunday 29 November 2026 in **25 stories**: one lead story plus 24 stories
in three columns (Politics & Power, Conflict & Security, and Money, Disaster
& Sport).

## Lead story

**Spain swings right: PP wins, Sanchez concedes after 8 years** — Feijoo's
People's Party takes 134 seats; with Vox's 52 it clears a majority. Sanchez
concedes as turnout nears 80%, a record.

## Other stories covered

- Pakistan sends troops to Saudi Arabia under the Saudi-Pakistan-Turkey
  defence pact as Houthi attacks mount; Swiss voters ease arms-export curbs.
- Israel: Netanyahu-Eisenkot unity talks end with no deal. Ukraine: Zelensky
  open to a ceasefire on the current front lines.
- Duterte faces an ICC trial from Monday; thousands rally in Tbilisi for the
  EU path; Tirana protests demand Rama resigns; court rejects Argentina's bid
  to halt Falklands oil.
- Russia claims 1,017 Ukrainian drones downed; Kyiv hits a refinery and the
  Rubicon drone unit inside Russia; Myanmar air raids kill about 50.
- Militants kill 11 coal miners in Balochistan; hackers breach the US Air
  Force's Cloud One platform; US forces down drones over RAF Lakenheath.
- Iran says two tankers hit mines in Hormuz; Sudan's army retakes Samsour.
- Markets: S&P heads for its worst November since 2008; Nvidia soars 19.9%
  in a week; the rial hits another record low; OPEC+ ends talks with no 2027
  targets.
- Disaster: 6.7 quake in Kamchatka; 5.0 quake near Los Angeles; storm alerts
  cover 63m Americans.
- Sport: France edge South Africa 40-34 to win the first Nations
  Championship.

## How it is built

`generate_image.py` draws the page deterministically with PIL (fixed story
data, fixed DejaVu fonts, no network, no timestamps). Run it to regenerate
the image:

```
python3 generate_image.py   # -> entry.png
```

`main.ts` only copies `entry.png` into `MAKEFUN_OUTPUT_DIR` (and verifies the
copy's sha256 matches). It uses the Node standard library only, starts no
other process, and writes nowhere else.
