# csv-dedupe-node

[![make.fun · u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/atu098/csv-dedupe-node/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/atu098/csv-dedupe-node/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

A one-pass Node CSV dedupe program (`main.mjs`, 951 characters):
whole-file read, whole-line Set dedupe keeping first occurrences
and original order, header printed once, one trailing empty line
ignored, every output line newline-terminated. `main.py` checks
the 1-1000 character gate and writes the program to
`/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`).
Verified locally against duplicate rows, quoted commas, a missing
final newline, an empty file, a header-only file, interior blank
rows, and a repeated header. Pure standard library.

Run: `python3 -P -s main.py`
