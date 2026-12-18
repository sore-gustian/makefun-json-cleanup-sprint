# First Wins, Sorted

[![make.fun](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/sore-gustian/makefun-json-cleanup-sprint/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/sore-gustian/makefun-json-cleanup-sprint/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

Entry for the [make.fun bounty](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88) "JSON Cleanup Sprint: One Program, Perfect Output".

The Node.js program buffers stdin as raw chunks and decodes once, so a multi-byte character split across chunk boundaries survives intact. A Set tracks ids already kept, which makes first-record-wins a single linear pass and leaves every surviving object untouched, preserving all of its fields exactly as parsed.

Sorting uses explicit less-than and greater-than comparisons instead of subtraction, so negative ids order numerically and ids near the safe-integer limit never blur together. Empty input writes `[]`, and stdout carries nothing but the resulting JSON array. Run `python3 main.py` and it writes the program to `/output/entry.txt`.
