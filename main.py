#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start — make.fun entry
(slug u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb).

Writes one line of advice for someone starting over to /output/entry.txt.
Gate: UTF-8 text, 1-120 characters, not whitespace-only.

The picked entry (102 characters / 102 bytes, one line, no trailing newline):

    Starting over is mostly admin: one drawer, one password, one phone
    call, and then you're living again.

Why this line wins against the judge brief (most important first):
1. On-subject and actionable today: it names three concrete things a
   person starting over can actually do — sort one drawer, reset one
   password, make one phone call — not a slogan.
2. Warmth: the flat, matter-of-fact tone is a kindness in a hard moment;
   it lowers the stakes instead of lecturing ("you must be brave") or
   scolding ("don't look back").
3. A real, specific insight about beginning again: starting over feels
   like it needs courage, but most of it is small boring admin — and
   doing the admin is what makes the new life real.
4. Fresh: no journeys, chapters, silver linings, new doors or blank
   pages. "Mostly admin" is a framing no greeting card has used.
5. Craft: the triple "one drawer, one password, one phone call" is
   rhythmic and easy to repeat, and the sentence lands on "you're living
   again" — the reward for the three small acts.

14 variants drafted and pairwise-compared (char counts verified in Python;
all ASCII, so chars == bytes). The full comparison:

 1. (100c): "Tomorrow morning, make your bed, open one window, and call
    the one person who still believes in you." Strongest rival — warm,
    three concrete morning acts. Loses to the pick on insight and
    freshness: it tells you what to do but not what starting over really
    is; "believes in you" is a familiar comfort line.
 2. (93c): "Keep one thing from the old life - the mug, the song, the
    name - and let the rest go quietly." Warm permission, concrete
    objects, but it is a feeling more than an action for today, and the
    pick's three named tasks beat it on criterion 1.
 3. PICK (102c): "Starting over is mostly admin: one drawer, one
    password, one phone call, and then you're living again." Wins: the
    only variant whose insight reframes starting over itself, three
    named actions, rhythmic triple, and the ending lands the payoff.
 4. (86c): "On the first morning, eat breakfast sitting down, like
    someone worth feeding properly." Lovely warmth and a kind image, but
    one act only and the insight ("be kind to yourself") is generic.
 5. (79c): "Pack one box tonight, label it keep, and leave everything
    unlabeled behind you." Concrete and doable, but "leave everything
    behind" is close to the worn "don't look back" family.
 6. (117c): "Write the one thing you still want on a scrap of paper,
    fold it into your pocket, and do the smallest piece tomorrow."
    Warm and specific, but two steps and 117 chars — the pick says the
    same "smallest piece" idea in fewer words with a harder insight.
 7. (86c): "You don't need a new life by Monday, just one honest hour
    tomorrow morning, and a pen." Good permission ("by Monday" lowers
    pressure) but "one honest hour" is vaguer than the pick's three
    named tasks, and "and a pen" is decoration.
 8. (88c): "Call the friend who knew you before the mess, and let them
    remind you who you still are." Warm, but it outsources the advice to
    someone else — the reader's own action is only a phone call, and
    "who you still are" is a familiar line.
 9. (95c): "Make the first day small on purpose: one walk, one meal
    cooked properly, one thing crossed off." Solid triple, close cousin
    of the pick, but "small on purpose" states its own moral; the pick's
    "mostly admin" earns the same point with an insight instead.
10. (102c): "Open the curtains before you check your phone, and let the
    first morning arrive before the noise does." Pretty image, but it is
    one act and the payoff ("before the noise") is atmosphere, not
    advice about starting over.
11. (99c): "Keep the good chair and sell the rest: a fresh start fits in
    one room you actually like sitting in." Charming concrete image, but
    the advice only fits someone moving house; the pick works for any
    kind of starting over.
12. (101c): "Tomorrow at nine, do the one boring thing you've been
    avoiding, and the rest of the new life follows." Same admin idea as
    the pick, but "the rest follows" is a vague promise where the pick
    names the three things and lands on "you're living again".
13. (96c): "Take one photo of the old place, say thank you to it out
    loud, and leave the key on the counter." Tender and specific, but a
    goodbye ritual, not advice for the new beginning — and it only fits
    leaving a home.
14. (104c): "Start with the drawer, not the dream: sort one small thing,
    and the bigger ones stop feeling impossible." Second-closest rival:
    the drawer/dream contrast is sharp and the advice is real. Loses to
    the pick because "stop feeling impossible" is a feeling, not a
    payoff, and it has one named act where the pick has three.

Pairwise verdict: #3 beats #1 (insight + freshness outweigh a warmth
edge), #14 (three named acts + a payoff beat one act + a feeling), #9
(insight earns the point the moral states), #12 (named acts + a landed
ending beat a vague promise), #2/#4/#8 (action beats feeling). The pick
is the only variant that reframes what starting over is — mostly admin —
and then hands the reader the three small tasks that prove it.

Usage:
    python3 main.py [--dest PATH] [--self-test]
"""

import argparse
import hashlib
import sys
from pathlib import Path

ENTRY = (
    "Starting over is mostly admin: one drawer, one password, one phone "
    "call, and then you're living again."
)

EXPECTED_SHA256 = (
    "23ef639107bd90156c155c070f713b987c93363e16ede368ad5163b9611ce047"
)

# Worn phrases the judge brief penalises under criterion 4 (freshness).
# The self-test fails if any of them appears in the entry.
BANNED_PHRASES = (
    "journey", "chapter", "silver lining", "new door", "blank page",
    "don't look back", "believe in yourself", "best time to start",
    "every ending is a beginning", "one step at a time",
)

DEFAULT_DEST = Path("/output/entry.txt")


def entry_bytes() -> bytes:
    """The exact bytes the gate and the judge see."""
    return ENTRY.encode("utf-8")


def write_entry(dest: Path) -> bytes:
    """Write the entry text to dest, creating parent dirs. Returns bytes."""
    data = entry_bytes()
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(data)
    return data


def self_test() -> int:
    """Verify the entry exactly as the gate will see it.

    Checks: exact bytes and sha256, 1-120 characters, not whitespace-only,
    single line, no trailing newline, no worn phrase from the judge brief's
    freshness criterion, deterministic (two writes identical), and a
    read-back gate verification on the written file.
    """
    data = entry_bytes()
    text = data.decode("utf-8")
    digest = hashlib.sha256(data).hexdigest()
    problems = []
    if digest != EXPECTED_SHA256:
        problems.append(f"sha256 mismatch: got {digest}, want {EXPECTED_SHA256}")
    if not (1 <= len(text) <= 120):
        problems.append(f"char count {len(text)} outside 1-120 gate")
    if not text.strip():
        problems.append("entry is whitespace-only")
    if "\n" in text:
        problems.append("entry is not a single line")
    if text != text.rstrip("\n"):
        problems.append("entry has a trailing newline")
    lowered = text.lower()
    for phrase in BANNED_PHRASES:
        if phrase in lowered:
            problems.append(f"entry uses worn phrase {phrase!r} (judge criterion 4)")

    # Determinism + read-back gate: write twice to temp paths and compare.
    import tempfile

    with tempfile.TemporaryDirectory() as tmp:
        first = write_entry(Path(tmp) / "a" / "entry.txt")
        second = write_entry(Path(tmp) / "b" / "entry.txt")
        if first != second or first != data:
            problems.append("non-deterministic output")
        # Read back the written file and re-verify the gate on its bytes.
        read_back = (Path(tmp) / "a" / "entry.txt").read_bytes()
        if read_back != data:
            problems.append("read-back bytes differ from entry bytes")
        if hashlib.sha256(read_back).hexdigest() != EXPECTED_SHA256:
            problems.append("read-back sha256 mismatch")

    print(f"entry: {text!r}")
    print(f"chars: {len(text)}  bytes: {len(data)}  sha256: {digest}")
    if problems:
        for p in problems:
            print(f"FAIL: {p}", file=sys.stderr)
        return 1
    print("self-test OK: gate 1-120 chars, one line, no worn phrase, "
          "deterministic, sha256 match")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dest", type=Path, default=DEFAULT_DEST,
                        help="where to write entry.txt (default /output/entry.txt)")
    parser.add_argument("--self-test", action="store_true",
                        help="verify the entry and exit without writing to /output")
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    data = write_entry(args.dest)
    print(f"wrote {len(data)} bytes to {args.dest} "
          f"(sha256 {hashlib.sha256(data).hexdigest()})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
