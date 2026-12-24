[![make.fun](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd.svg)](https://make.fun/c/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd)
[![rank](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd/seviragrup45/empty-mug-3pm/rank.svg)](https://make.fun/c/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd)
[![reward](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd/seviragrup45/empty-mug-3pm/reward.svg)](https://make.fun/c/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd)

# I Can't Watch a 4th

This repository is an entry for the make.fun competition [Empty Mug, 3 PM: The Refill Text](https://make.fun/c/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd). Having logged three increasingly desperate tilt checks at 2:19, 2:38, and 2:56 PM, the empty desk mug texts at 3 PM to demand a refill before it has to witness a fourth attempt.

## Entry

> 2:19, 2:38, 2:56 PM. Three times you tilted me hoping a drop grew back. It didn't. Refill me. I can't watch a 4th.

## What main.py Does

`main.py` is deterministic and uses only the Python standard library. It defines the single-line `ENTRY` constant, validates that it is non-blank, contains no line breaks, and is at most 158 characters long, and writes `ENTRY` followed by a trailing newline to `entry.txt` inside the directory specified by `MAKEFUN_OUTPUT_DIR` (or `/output` if unset), creating that directory if needed.

## Run

```bash
python3 main.py
```

Example with `MAKEFUN_OUTPUT_DIR`:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/mug-out python3 main.py
cat /tmp/mug-out/entry.txt
```
