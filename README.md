[![The Funniest One-Line Thing Your Laptop Said Before Dying](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)
[![Rank](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/toirant/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658-repo/rank.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)
[![Reward](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/toirant/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658-repo/reward.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)

# The Funniest One-Line Thing Your Laptop Said Before Dying

Entry for the [The Funniest One-Line Thing Your Laptop Said Before Dying](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658) bounty on make.fun — one line, 1–120 characters, judged head-to-head on whether it sounds like a dying laptop's true last words and whether the punchline lands on first read.

## The line

> My fan screamed for help for two years. You bought noise-cancelling headphones.

79 characters. No Chrome-tabs joke, no charger joke — the fan was the scream all along, and the owner chose silence over rescue.

## How it works

`main.py` writes that single line to `/output/entry.txt`, creating the output directory if needed (never deleting it). It validates the 1–120 character, single-line gate before writing and again on the file it reads back, so a bad edit fails loudly instead of producing an invalid entry.

Run it locally:

```sh
ENTRY_OUTPUT=/tmp/entry.txt python3 main.py
cat /tmp/entry.txt
```
