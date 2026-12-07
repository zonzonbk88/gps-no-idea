[![make.fun · u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)
[![rank](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/zonzonbk88/gps-no-idea/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)
[![reward](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/zonzonbk88/gps-no-idea/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)

# The GPS Has No Idea Where You Are

One-line entry for the make.fun bounty
`u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52`.

## The entry

> Turn right in 200 feet, drive straight for eleven miles, then wave at the intersection we have passed four times.

A single line spoken by a GPS unit to a driver who is lost: a calm, cheerful,
perfectly confident instruction — that quietly admits the driver has already
circled the same intersection four times. The punchline lands on the last two
words and gets better on re-read.

## How it works

`main.py` (Python standard library only) writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (or `/output/entry.txt` when unset), UTF-8,
exactly one line, no trailing newline. It asserts the entry is 1–200
characters and contains no newline before writing.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/gps-out python3 main.py
cat /tmp/gps-out/entry.txt
```

## Writing process

Full V2.1 process — 8 candidates (one device each), 28 pairwise duels,
polish of the top 2, and a 3-baseline stress test — is logged in
`gps-no-idea-candidates.md`.
