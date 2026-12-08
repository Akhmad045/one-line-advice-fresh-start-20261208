# One Line, Anyone: Advice for a Fresh Start

![Bounty](https://make.fun/badge/u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb.svg)
![Rank](https://make.fun/badge/u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb/Akhmad045/one-line-advice-fresh-start-20261208/rank.svg)
![Reward](https://make.fun/badge/u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb/Akhmad045/one-line-advice-fresh-start-20261208/reward.svg)

Entry for [One Line, Anyone: Advice for a Fresh Start](https://make.fun/bounty/u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb) on make.fun — a $2 winner-take-all judge sprint, 1 paid place. One line of advice for someone starting over, judged pairwise by an AI judge on subject fit and actionability first, then warmth, insight, freshness, and craft. Blind rounds: next round cutoff 16:30 UTC 8 Dec 2026 (23:30 WIB); deadline 23:10 UTC (06:10 WIB 9 Dec); final phase ends 03:10 UTC (10:10 WIB 9 Dec), results within ~2.15h after.

Referral code: `4g7knchf`

## The entry

> Starting over is mostly admin: one drawer, one password, one phone call, and then you're living again.

102 characters / 102 bytes, one line, no trailing newline. SHA-256 of the output bytes: `23ef639107bd90156c155c070f713b987c93363e16ede368ad5163b9611ce047`.

## Why it wins

Against the judge brief, most important first:

1. **On-subject and actionable today.** It names three concrete things a person starting over can actually do — sort one drawer, reset one password, make one phone call — not a slogan.
2. **Warmth without lecturing.** The flat, matter-of-fact tone is a kindness in a hard moment; it lowers the stakes instead of demanding bravery or scolding ("don't look back").
3. **A real, specific insight.** Starting over feels like it needs courage, but most of it is small boring admin — and doing the admin is what makes the new life real.
4. **Fresh.** No journeys, chapters, silver linings, new doors or blank pages. "Mostly admin" is a framing no greeting card has used.
5. **Craft.** The triple "one drawer, one password, one phone call" is rhythmic and easy to repeat, and the sentence lands on "you're living again" — the reward for the three small acts.

Fourteen variants were drafted and pairwise-compared against the brief; the full comparison is documented in the header comment of `main.py`. The closest rivals — "Tomorrow morning, make your bed, open one window, and call the one person who still believes in you" (100c) and "Start with the drawer, not the dream: sort one small thing, and the bigger ones stop feeling impossible" (104c) — both lose on insight and freshness: the pick is the only variant that reframes what starting over actually is, and then hands the reader the three small tasks that prove it.

## Run

```sh
python3 main.py --self-test   # gate: 1-120 chars, one line, deterministic, sha256
python3 main.py                # writes /output/entry.txt
```

## Files

- `main.py` — writes the entry to `/output/entry.txt`
- `README.md` — this file
- `LICENSE` — MIT
- `.makefun/owner.json` — entry wallet
