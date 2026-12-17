#!/usr/bin/env python3
"""Write the judged Node CSV-dedupe program to entry.txt."""

# Draft notes for this CSV dedupe sprint specifically:
# - The judged text is the Node program itself, so every character
#   under the 1000 cap must earn its place; 951 are used.
# - Rows compare as whole lines, so parsing CSV fields would be
#   slower and wrong: quoted commas must not redefine duplicates.
# - One whole-file read plus split('\n') is Node's fast path;
#   streaming line-by-line only adds per-row machinery.
# - A Set gives average O(1) membership per row, keeping the
#   dedupe a single linear pass with first occurrences in order.
# - seen.add plus a size check is one hash probe per row,
#   where has-then-add would probe the same row twice.
# - The header is seeded into the Set and emitted first, so it
#   prints once unchanged and a repeated header row is dropped.
# - Only a single trailing empty line is dropped; an interior
#   blank row is a real row and dedupes like any other.
# - Joining once plus one final newline ends every output line
#   in a newline, even when the last input row had none.
# - Scanning /input maps each <id>.in to <id>.out without
#   hard-coding an id; no deps, no regex, no order-killing sort.

import os
import sys

# The Node program judged as main.mjs. Kept readable rather
# than golfed: clarity is scored after correctness/speed.
NODE = """// main.mjs - one-pass CSV dedupe: first row wins, order kept.
// Rows compare as whole lines, so no field parsing is needed.
import { readFileSync, writeFileSync, readdirSync, mkdirSync } from 'node:fs';

mkdirSync('/output', { recursive: true });
for (const name of readdirSync('/input')) {
  if (!name.endsWith('.in')) continue;
  const outPath = '/output/' + name.slice(0, -3) + '.out';
  const text = readFileSync('/input/' + name, 'utf8');
  if (!text) { writeFileSync(outPath, ''); continue; }
  const rows = text.split('\\n');
  if (rows[rows.length - 1] === '') rows.pop(); // trailing empty line
  const seen = new Set([rows[0]]); // header: printed once, unchanged
  const out = [rows[0]];
  for (let i = 1; i < rows.length; i++) {
    const row = rows[i], size = seen.size;
    seen.add(row); // one hash probe: size grows only for a new row
    if (seen.size !== size) out.push(row);
  }
  writeFileSync(outPath, out.join('\\n') + '\\n');
}
"""


def main() -> int:
    # Gate self-check: entry.txt must be 1..1000 characters
    # of UTF-8 text and not only whitespace.
    if not 1 <= len(NODE) <= 1000 or not NODE.strip():
        print(f"gate fail: {len(NODE)} chars", file=sys.stderr)
        return 1
    # The grader writes to /output; MAKEFUN_OUTPUT_DIR lets
    # the same program be verified locally without root.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(NODE)
    print(f"wrote {len(NODE)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
