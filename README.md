# Fastest Run-Length Encoder

[![make.fun · u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/lanche1234/makefun-lanche/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/lanche1234/makefun-lanche/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)

A Python 3.13 (standard library only) entry for make.fun's *Fastest Run-Length
Encoder* bounty: encode one line of lowercase letters (`a`–`z`, up to 900,000
of them) as run-length pairs and do it in as little CPU time as possible.

`aaabbc` → `a3b2c1`, `abcd` → `a1b1c1d1`, `zzzzzzzzzz` → `z10`,
`abba` → `a1b2a1`, 900,000 × `f` → `f900000`.

## Entry point

`main.py` at the repository root. The grader runs `python3 -P -s main.py`.
Each run handles exactly one test case:

- the input is the only file in `/input` (`/input/<id>.in`, one line of letters
  plus an optional line end),
- the answer goes to `/output/<id>.out` as one line (`<id>` is the input's
  name without `.in`).

The input and output directories can be overridden with the environment
variables `MAKEFUN_INPUT_DIR` and `MAKEFUN_OUTPUT_DIR` (defaults `/input` and
`/output`), which is what the local driver uses.

No third-party packages, no network, no files outside the repository.

## How it works

The program is a single file with no imports beyond `os`.

1. **Read** the one input file as bytes, strip any trailing `\r` / `\n`, and
   encode the raw bytes (no decoding needed: the alphabet is ASCII).
2. **Fast paths** decided with C-level scans only:
   - *one run for the whole line* — a 64-byte sample check followed by
     `bytes.count`, then `letter + str(n)` (e.g. the 900,000 × `f` case);
   - *every run of length one* — 26 `bytes.find` lookups for a doubled letter;
     when none exists the answer is just the line interleaved with `1`, built
     by two slice assignments into a `bytearray`;
   - *very long runs* — runs of 512+ letters are located with `bytes.find` and
     their ends with a `startswith` exponential + binary search, then emitted
     directly; the Python loop only sees the short-run stretches around them.
3. **Hot loop** — a tight `for` over the bytes with a `bytearray` output:
   one `append` for the letter and one `+=` of a precomputed decimal count
   (a 1,000-entry table of `str(n).encode()`), with `try`/`except IndexError`
   covering counts of 1,000 and above at zero cost on the common path.
4. **Write** the bytes plus a final `\n` to `/output/<id>.out`.

Everything else (regex `re.sub`, `itertools.groupby`, a plain `str` loop) was
benchmarked and lost: `import re` alone costs ~9 ms per process here, which
is more than the whole loop on the small cases, and `groupby` pays a Python
call per run while the byte loop pays ~25 ns per character.

## Measured locally (Python 3.11.9, Windows 11, min of repeated runs)

Synthetic cases shaped like the hidden pack (single letter, 900,000-letter
run, alternating letters, alphabet cycle, random 2-letter and 26-letter
lines, long runs among short ones, digit-boundary runs, 3-letter and
halving distributions). Net wall time over 10 cases, each in a fresh
process, minus a do-nothing program timed the same way:

| implementation | net time (ms) |
|---|---|
| `itertools.groupby` (reference style) | 408 |
| plain `str` loop | 394 |
| `re.sub` with a function | 672 |
| `bytes` loop, no fast paths | 298 |
| **this entry** | **116** |

Per case the net time (excluding the ~20 ms interpreter start) is 2–4 ms on
the degenerate cases (single letter, the 900,000-letter single run, the
all-singleton lines), and 10–24 ms on the 900,000-letter mixed lines — well
inside every cap (0.75 s / 1.3 s).

## Correctness checks

- the three public examples, byte-for-byte against the kit's reference
  outputs;
- single letter, one 900,000-letter run, two-letter alternation, 26-letter
  cycle, random 2-letter and 26-letter lines, long runs among short ones,
  runs of 8/9/10/11, 98–101, 998–1001, 9,998–10,001, 99,999 and 100,000,
  LF / CRLF / no line end, plus 120 randomized inputs — all compared against
  an independent byte-by-byte reference encoder, and each case run twice to
  confirm identical output.

## License

MIT — see [LICENSE](LICENSE).
