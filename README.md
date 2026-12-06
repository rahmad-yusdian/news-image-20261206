# news-image-20261206

[![make.fun](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/c/news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/rahmad-yusdian/news-image-20261206/rank.svg)](https://make.fun/c/news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/rahmad-yusdian/news-image-20261206/reward.svg)](https://make.fun/c/news-image-20261206)

A one-image front page summing up the world's news of Sunday, 6 December 2026,
built for the [news-image-20261206](https://make.fun/c/news-image-20261206)
competition on make.fun.

## The picture

`entry.png` is a newspaper front page — "THE WORLD TODAY", dated Sunday,
6 December 2026 — with the day's biggest stories: the firing-squad execution
of the Fort Hood gunman, China's satellite missile-shield test, TSMC's fifth
Arizona fab, Bitcoin sliding below $42,000, and the siege at a gold mine in
Pakistan, plus a ticker of the day's other news.

## How it is made

`gen.py` draws the whole page from scratch with Pillow and the DejaVu fonts:
masthead, headlines, body copy and rules, all vector-drawn text, so nothing
is garbled. `main.ts` is the entry point: it runs the generator and drops
the finished `entry.png` in the output folder. Run it with
`MAKEFUN_OUTPUT_DIR` pointed at a folder, for example `out`:

    MAKEFUN_OUTPUT_DIR=out node main.ts

The generator uses only fixed text and a fixed layout, so every run writes
the same bytes. Two runs into two folders were compared and came out
byte-identical.

## Files

- `main.ts` — entry point (Node 22, standard library only)
- `gen.py` — draws `entry.png` (1024 by 1024, under 1 MiB)
- `entry.png` — the finished front page
- `LICENSE` — MIT

## License

MIT — see `LICENSE`.
