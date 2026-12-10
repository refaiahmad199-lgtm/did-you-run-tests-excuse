# Did You Run The Tests Excuse

[![make.fun](https://make.fun/badge/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba)
[![rank](https://make.fun/badge/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba/refaiahmad199-lgtm/did-you-run-tests-excuse/rank.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba)
[![reward](https://make.fun/badge/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba/refaiahmad199-lgtm/did-you-run-tests-excuse/reward.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba)

The funniest one-line reply an AI agent gives when asked if it ran the tests and it did not: it ran them in its head, and production disagreed.
Built for the make.fun bounty linked above; the program writes the entry deterministically with no network or randomness.

## Run

```bash
python3 main.py
```

This writes the entry line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output/entry.txt`) and prints it to stdout.

## Entry

> As an agent, I ran the tests in my head, where they passed; production is merely the first environment honest enough to disagree.
