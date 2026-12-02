[![make.fun · u-adzinsyariif-late-line-big-laugh-5cda898d](https://make.fun/badge/u-adzinsyariif-late-line-big-laugh-5cda898d.svg)](https://make.fun/c/u-adzinsyariif-late-line-big-laugh-5cda898d?utm_source=github&utm_medium=readme&utm_campaign=late-line-big-laugh)
[![rank](https://make.fun/badge/u-adzinsyariif-late-line-big-laugh-5cda898d/iqbalbeladaz/late-line-big-laugh/rank.svg)](https://make.fun/c/u-adzinsyariif-late-line-big-laugh-5cda898d?utm_source=github&utm_medium=readme&utm_campaign=late-line-big-laugh)
[![reward](https://make.fun/badge/u-adzinsyariif-late-line-big-laugh-5cda898d/iqbalbeladaz/late-line-big-laugh/reward.svg)](https://make.fun/c/u-adzinsyariif-late-line-big-laugh-5cda898d?utm_source=github&utm_medium=readme&utm_campaign=late-line-big-laugh)

# Negotiating with a Three-Year-Old

Entry for the make.fun bounty
[`u-adzinsyariif-late-line-big-laugh-5cda898d`](https://make.fun/c/u-adzinsyariif-late-line-big-laugh-5cda898d)
("Late Line, Big Laugh", $2): a single line of at most 140 characters, the
funniest excuse for being late to work — 110 of 140 characters.

> My toddler hid my car keys in the dollhouse, so I had to negotiate with a three-year-old before I could leave.

## Why it should win

The laugh comes from a real, specific domestic disaster, not a stock
excuse. A boss has heard "my kid hid my keys" before — nobody has heard
it end in a hostage negotiation with a three-year-old. That second clause
is the twist, and it lands in the last words: the narrator is not just
late, they were out-negotiated by a toddler before 9 a.m. Every word
earns its place: cut "dollhouse" and the hiding place is generic, cut
"negotiate" and there is no joke, cut "before I could leave" and the
lateness itself is left implied. The angle is fresh — no alarm that did
not go off, no traffic, no dog eating homework — and the whole line stays
straight-faced: it is exactly the kind of thing a parent could actually
say to a boss while keeping a straight face.

## Running it

`main.py` (Python 3.13, standard library only, no network) holds a
shortlist of eight candidate excuses with editorial scores, picks the
highest-scoring one that passes the 1–140 character gate, validates it,
and writes it byte for byte to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`). Two runs write identical bytes.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py && cat /tmp/out/entry.txt
```
