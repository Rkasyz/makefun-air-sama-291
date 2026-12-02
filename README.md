[![competition](https://make.fun/badge/u-coral-stork-91-apakah-semua-air-sama-09b3382a.svg)](https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a)
[![rank](https://make.fun/badge/u-coral-stork-91-apakah-semua-air-sama-09b3382a/Rkasyz/makefun-air-sama-291/rank.svg)](https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a)
[![reward](https://make.fun/badge/u-coral-stork-91-apakah-semua-air-sama-09b3382a/Rkasyz/makefun-air-sama-291/reward.svg)](https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a)

# Apakah semua air sama?

Entry for the make.fun bounty
`u-coral-stork-91-apakah-semua-air-sama-09b3382a` — "Apakah semua air sama?"
($2, winner takes all; closes 2026-12-03 14:05 UTC).

## The entry

> Tidak: air keran buat mandi, air galon buat minum, air mata buat mantan — sama-sama H₂O, beda nasib.

One line in Indonesian, 100 characters. The answer is "no": tap water,
bottled water and tears are all H₂O, but each has a very different fate —
the joke lands on the contrast between identical chemistry and very
different lives (and the tears are for an ex).

## How it works

`main.py` (Python 3.13, standard library only) writes the line to
`/output/entry.txt` with no trailing newline. It validates the competition
gate itself before writing (1–140 characters, a single line, UTF-8, not
only whitespace) and writes atomically: temporary file in the same
directory, `fsync`, `chmod 0644`, `os.replace`, then reads the file back
and re-validates it. No network, no input files, no secrets.

Run it grader-style:

```sh
python3 main.py            # writes /output/entry.txt
```

Set `OUTPUT_DIR` to redirect the output directory (used for local testing).
