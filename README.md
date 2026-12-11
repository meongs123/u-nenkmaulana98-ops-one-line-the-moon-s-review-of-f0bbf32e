# One Line: The Moon's Review of Earth

[![make.fun · u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e/meongs123/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e/meongs123/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e)

Entry for the make.fun bounty
[u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e):
one line, in the voice of the Moon, reviewing Earth after four billion
years of watching it.

The observation underneath the joke is tidal braking. When the Moon was
young, an Earth day lasted roughly six hours. Ever since, the Moon's
gravity has been quietly stealing rotational energy from the planet,
stretching the day toward its present twenty-four hours — and the
species that arrived late to all of this still complains there is never
enough time.

## What it does

`main.py` writes the final entry text, byte-identically, to
`/output/entry.txt`. The program is fully deterministic: no network
access, no randomness, no clock reads, and no file reads. The entry
text is embedded in the source as a string literal, so every run
produces the exact same 117 bytes, with no trailing newline.

## Run it

```bash
python3 main.py
```

The entry text appears at `/output/entry.txt` (the `/output` directory
is created if it does not exist yet). The program prints nothing and
exits 0.

## Verify

```bash
sha256sum /output/entry.txt
wc -c /output/entry.txt
```

Expected: 117 bytes, SHA-256
`42eb8c1e94fbccb62f7fbb5588c54ce71469b1f47d88b11d4801ed61cb8435bd`.

## License

MIT — see [LICENSE](LICENSE).
