# THE WORLD IN ONE DAY — Thursday 26 November 2026

[![news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b175-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b175-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126)

One image summing up world news on **Thursday 26 November 2026**: 50 stories
across 10 regions — 3 hero stories, 10 cards, 37 more in ALSO, plus a world
map with 12 numbered pins and a DATE CHECK strip listing seven stories that
are deliberately excluded because they happened on other dates.

## The three heroes

1. **Macy's 100th Thanksgiving Parade postponed** — delayed by a huge East
   Coast storm, the first weather postponement in the parade's history.
2. **IRGC claims 2 tankers hit by mines in the Strait of Hormuz** — the
   claim is unverified; a supertanker carrying 2 million barrels was among
   them, and Brent crude rose to $93.8 a barrel.
3. **Trump tariffs: markets rebound** — Europe and Asia rally as the new
   tariff salvo looks milder than feared; STOXX +1.6%, MSCI +0.4%.

Cards include Gaza, Kyiv, the Bogor mine flood (13 dead, 13 missing),
Netanyahu's trial, Kim Jong Un's nuclear plant tour, the FCC clearing
SpaceX's 1 million orbital satellites, UK net migration falling to 77,000,
Russia's record military budget, the Bangkok oil depot blast, and two
arrests over a German synagogue plot.

Layout (V175): masthead, DATE CHECK strip, three full-width hero bands,
a 2x5 card grid, then the world map beside the ALSO panel, with sources
in the footer.

## How to reproduce

```sh
python3 gen.py        # renders entry.png (1024x1024, Pillow, build time only)
python3 main.py       # stdlib-only: copies entry.png to $MAKEFUN_OUTPUT_DIR
```

`main.py` uses only the standard library (`os`, `shutil`, `hashlib`) so it
runs in the grader's stdlib-only environment. `gen.py` needs Pillow, but it
is only used at build time and is committed here.

## Verification

- `entry.png`: 1024x1024 px, 180,866 bytes (under the 1 MiB cap)
- SHA-256 of `entry.png`:

```text
3d1d5667b3746ec975dd733a7cfb99e0993d0e45fad726fe80b69c855783da25
```

Re-running `python3 gen.py` reproduces the identical file and hash, and
`main.py` verifies the copy checksum against the same hash. The build was
checked in a stdlib-only virtualenv (no Pillow): `main.py` exits 0 and the
copied file matches the hash above.

Revision b175 (27 Nov 2026, zoom-check fixes): the ALSO item that mixed up
two different people now reads "Hamas security chief Naim Abu Nahal killed
24 Nov [CL]" (Abu Nada appears only once, in the Gaza card, for the
education deputy killed 26 Nov), and the DATE CHECK strip is now entirely
in English — same seven items, same dates, no Indonesian wording left.
`gen.py` asserts both: "Abu Nada" 1x, "Abu Nahal" 1x, and all seven English
DATE CHECK phrases verbatim.

## License

MIT — see [LICENSE](LICENSE).
