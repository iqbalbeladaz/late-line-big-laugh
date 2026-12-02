#!/usr/bin/env python3
"""Late Line, Big Laugh.

Entry for the make.fun bounty
u-adzinsyariif-late-line-big-laugh-5cda898d.

The program holds a shortlist of one-line excuses for being late to work,
scores each one with a small editorial rubric, and writes the best-scoring
valid line (1-140 characters, a single line, not only white space) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The rubric follows the judge's brief, in its order: clearly an excuse for
being late to work (not a general workplace joke), a sharp twist that lands
in the line itself, fresh and surprising rather than a stock excuse, short
and punchy, and straight-faced enough that a boss might actually hear it.
The rubric is deliberately simple and fully deterministic: every candidate
carries an editorial score assigned when it was written, and the program
only ever picks the highest-scoring candidate that passes the gate. Two
runs therefore write byte-identical output.

Python 3.13, standard library only, no network, no environment secrets.
"""

import os
import sys

MAX_CHARS = 140

# Each candidate: the excuse itself and an editorial score out of 10,
# judged on the bounty brief: on-subject late-for-work excuse, twist,
# freshness, punch, believability.
CANDIDATES = [
    {
        "text": (
            "My toddler hid my car keys in the dollhouse, so I had to "
            "negotiate with a three-year-old before I could leave."
        ),
        "score": 9.5,
        "note": (
            "Winner: a real, specific domestic disaster with a second "
            "punch — the negotiation. A boss has heard 'my kid hid my "
            "keys' before; nobody has heard it end in a hostage "
            "negotiation with a three-year-old. The twist lands in the "
            "last words and the whole line stays straight-faced."
        ),
    },
    {
        "text": (
            "The bus driver recognised me, waved, and drove straight "
            "past, so I chased the bus six blocks in my work shoes."
        ),
        "score": 9.0,
        "note": (
            "Strong: the wave is the betrayal, and chasing the bus in "
            "work shoes is a vivid, believable image. Slightly weaker "
            "than the winner because the twist is in the middle, not "
            "the last words."
        ),
    },
    {
        "text": (
            "The lift broke down between floors, so I spent forty "
            "minutes bonding with a man called Dave who also works here."
        ),
        "score": 8.5,
        "note": (
            "Good closer ('a man called Dave who also works here'), but "
            "a broken lift is a familiar excuse and the joke leans on "
            "the name rather than the situation."
        ),
    },
    {
        "text": (
            "My cat knocked my keys behind the fridge, and I spent "
            "twenty minutes fishing them out with a spatula like a "
            "professional."
        ),
        "score": 8.5,
        "note": (
            "Believable and visual ('like a professional' is the "
            "punch), but a cat knocking things over is a well-worn "
            "shape, so it loses on freshness."
        ),
    },
    {
        "text": (
            "My smart fridge ordered groceries at 3 a.m. and I had to "
            "sign for them in my pyjamas, so technically the fridge was "
            "late, not me."
        ),
        "score": 8.0,
        "note": (
            "A fresh gadget angle with a neat blame-shift at the end, "
            "but it is the longest line and the 'technically' framing "
            "explains the joke instead of landing it."
        ),
    },
    {
        "text": (
            "My satnav rerouted me through a wedding, and I couldn't "
            "leave before the first dance."
        ),
        "score": 8.0,
        "note": (
            "Short, surprising, and the politeness of staying for the "
            "dance is charming — but a satnav detour is a stock excuse "
            "shape and the lateness itself is left implied."
        ),
    },
    {
        "text": (
            "I left on time, but my neighbour's parrot learned my alarm "
            "sound and kept resetting it."
        ),
        "score": 7.5,
        "note": (
            "An original image, but the parrot resetting an alarm "
            "strains belief and the line spends its first clause "
            "protesting innocence."
        ),
    },
    {
        "text": (
            "I was locked out by my own smart lock, which decided I "
            "looked suspicious and called the police on me."
        ),
        "score": 8.0,
        "note": (
            "A fresh gadget angle with a neat escalation — the lock "
            "does not just fail, it reports you. Slightly weaker than "
            "the winner because the lateness itself is left implied."
        ),
    },
]


def is_valid(text):
    """The bounty gate: 1-140 characters, one line, not only white space."""
    if not isinstance(text, str):
        return False
    if not 1 <= len(text) <= MAX_CHARS:
        return False
    if not text.strip():
        return False
    if "\n" in text or "\r" in text:
        return False
    return True


def pick_best(candidates):
    """Highest editorial score among gate-valid candidates.

    Ties break toward the shorter text, then toward the earlier entry in
    the list, so the choice is fully deterministic: the same shortlist
    always yields the same excuse, byte for byte.
    """
    valid = [c for c in candidates if is_valid(c["text"])]
    if not valid:
        raise ValueError("no candidate passes the 1-140 character gate")
    valid.sort(key=lambda c: (-c["score"], len(c["text"])))
    return valid[0]


def main():
    chosen = pick_best(CANDIDATES)
    text = chosen["text"]

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)

    print(text)
    print(f"[{len(text)} characters, {len(text.encode('utf-8'))} bytes, "
          f"{len(text.split())} words, score {chosen['score']}/10 "
          f"-> {out_path}]")
    return 0


if __name__ == "__main__":
    sys.exit(main())
