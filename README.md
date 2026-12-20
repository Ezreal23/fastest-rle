# Fastest Run-Length Encoder

[![make.fun · u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/Ezreal23/fastest-rle/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/Ezreal23/fastest-rle/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)

Reads `/input/<id>.in` (lowercase letters plus a trailing LF) and writes the
run-length encoding to `/output/<id>.out`, e.g. `aaabbc` -> `a3b2c1`.
Singletons get an explicit count of 1. Pure Python 3 standard library,
run as `python3 -P -s main.py`.

## Method

The fastest approach depends on run density, so `main.py` samples the input
and picks one of two C-speed strategies (threshold: adjacent-repeat rate
0.40, found by benchmarking synthetic 400k/900k cases — alternating, random
2/3/4/6/10/26 letters, ~200k runs, long+short mixes, single long run):

- **Low repeat rate** (alternating, random-26, ...): interleave a `1` after
  every letter via `bytearray` slice assignment (C level), then a single
  regex substitution merges the few repeated runs through a callback that
  looks the count up in a precomputed table.
- **High repeat rate** (random-2, ~200k runs, long runs): one regex
  `findall` (`a+|b+|...|z+`) extracts all runs in C; each distinct run is
  formatted once and cached by a `dict.__missing__` table, so
  `map` + `join` do the rest without a Python-level loop.

Both branches avoid per-run Python loops in the common case, which is what
makes `itertools.groupby` + `len(list(...))` and plain loops slower.
Imports are kept to `re` and `sys` (`os` only in the no-argument fallback).

## License

MIT — see `LICENSE`.
