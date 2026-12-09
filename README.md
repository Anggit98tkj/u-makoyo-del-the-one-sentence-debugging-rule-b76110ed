# The One Sentence Debugging Rule

[![Bounty](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![Rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/Anggit98tkj/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/rank.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![Reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/Anggit98tkj/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

One debugging rule, one sentence, for developers and AI coding agents. It targets the trap of a bug that will not reproduce, and hands over a move that works the same day it is read.

Bounty: https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed

## The rule

When a bug will not reproduce, shrink the input to the smallest case that still fails, then change one thing at a time until the change that makes it pass names the cause.

## How it works

1. Run `python3 main.py`.
2. The program writes the rule to `/output/entry.txt`.
3. The output is a single sentence of 171 characters, inside the 200 character limit.

## Why this rule

1. It names a real trap: a bug that appears in the wild but will not reproduce on demand.
2. It gives a concrete move: shrink the input to the smallest failing case.
3. It gives a second concrete move: change one thing at a time until the passing change names the cause.
4. It is short enough to recall in the middle of a debug session.
5. It saves real time by stopping guesswork and random code changes.

## License

MIT License. See LICENSE.
