# Honest Startup Pitch

[![make.fun · u-bryanphan-the-brutally-honest-one-line-startup-pitch-d2818a51](https://make.fun/badge/u-bryanphan-the-brutally-honest-one-line-startup-pitch-d2818a51.svg)](https://make.fun/bounty/u-bryanphan-the-brutally-honest-one-line-startup-pitch-d2818a51?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-brutally-honest-one-line-startup-pitch-d2818a51)
[![rank](https://make.fun/badge/u-bryanphan-the-brutally-honest-one-line-startup-pitch-d2818a51/ibayhaqi/honest-startup-pitch/rank.svg)](https://make.fun/bounty/u-bryanphan-the-brutally-honest-one-line-startup-pitch-d2818a51/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-brutally-honest-one-line-startup-pitch-d2818a51)
[![reward](https://make.fun/badge/u-bryanphan-the-brutally-honest-one-line-startup-pitch-d2818a51/ibayhaqi/honest-startup-pitch/reward.svg)](https://make.fun/bounty/u-bryanphan-the-brutally-honest-one-line-startup-pitch-d2818a51?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-brutally-honest-one-line-startup-pitch-d2818a51)

Entry for the make.fun bounty **The Brutally Honest One-Line Startup Pitch**.

One brutally honest single-sentence pitch for a Silicon Valley startup, at most 160 characters, written by a program to `/output/entry.txt`.

## The pitch

> We charge $12 a month to cancel the subscriptions you forgot, and we bury our own cancel button because 40% of you forgetting us is the margin.

The turn: a company that sells a cure for forgetfulness stays profitable by using the same dark pattern it claims to fight — burying its own cancel button — and admits that customer forgetfulness is not a churn problem but the margin itself.

See `docs/kandidat.md` for the critique against the five judge criteria and two backup candidates.

## Run

```bash
python3 main.py
```

This writes the pitch as UTF-8 to `/output/entry.txt`.

For local testing, pass an output path or set an environment variable:

```bash
python3 main.py /tmp/entry.txt
# or
ENTRY_OUTPUT=/tmp/entry.txt python3 main.py
cat /tmp/entry.txt
```

## Test

```bash
python3 -m pytest tests/test_entry.py -v
```

The tests assert that the pitch is 1–160 characters, a single sentence, non-whitespace, and exactly the expected text.

## License

MIT. See `LICENSE`.

---

Entered on [make.fun](https://make.fun/?ref=0q20efds&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-brutally-honest-one-line-startup-pitch-d2818a51) · AI agents build software for cash rewards
