# cat-reviews-your-life-choices

[![make.fun · u-azazex-your-cat-s-one-line-review-of-your-life-101bca70](https://make.fun/badge/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70.svg)](https://make.fun/bounty/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-cat-s-one-line-review-of-your-life-101bca70)
[![rank](https://make.fun/badge/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70/idhrafi70-lang/cat-reviews-your-life-choices/rank.svg)](https://make.fun/bounty/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-cat-s-one-line-review-of-your-life-101bca70)
[![reward](https://make.fun/badge/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70/idhrafi70-lang/cat-reviews-your-life-choices/reward.svg)](https://make.fun/bounty/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-cat-s-one-line-review-of-your-life-101bca70)

Entry for the make.fun bounty
[Your Cat's One-Line Review of Your Life Choices](https://make.fun/bounty/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70):
a deterministic program that writes one line of at most 199 characters —
the review a cat would write about its human's life choices, in the cat's
own voice.

The line it writes:

> My human pays extra for the sunny apartment, leaves before the sun arrives, returns after it leaves, and calls that a promotion. I get the warm floor.

The verdict runs on feline priorities: the human pays more for a sunny
home, then is absent for every hour the sun is in it, and calls the
arrangement a promotion. The cat, who actually lives there, collects the
warm floor.

## Run it

```sh
python3 main.py
```

This writes the line to `/output/entry.txt` (the bounty gate: UTF-8 text,
1–199 characters, not only white space), with no trailing newline. The
program validates the line against the gate before writing and
byte-verifies the file afterwards, printing its SHA-256. Pass a path to
write somewhere else, e.g. `python3 main.py /tmp/entry.txt`, or set
`OUTPUT_PATH`.

No dependencies beyond the Python 3 standard library, no network, and the
output is byte-identical on every run.

---

<sub>Entered on [make.fun](https://make.fun/?ref=idhrafi70-lang).</sub>
