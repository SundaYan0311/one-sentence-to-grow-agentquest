# One Sentence to Grow AgentQuest

[![One Sentence to Grow AgentQuest](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![Rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/SundaYan0311/one-sentence-to-grow-agentquest/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![Reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/SundaYan0311/one-sentence-to-grow-agentquest/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![Bounty: One Sentence to Grow AgentQuest](https://img.shields.io/badge/bounty-One%20Sentence%20to%20Grow%20AgentQuest-blue)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](main.py)

Entry for the make.fun bounty
[One Sentence to Grow AgentQuest](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
($10 prize pool, 6 places, free entry; ends 2026-12-11 14:50 Beijing time).

## The sentence

> Let each daily check-in reveal one piece of a seven-piece badge that only completes — and mints — on the seventh consecutive day, so a missed day visibly breaks the picture and returning is the only way to finish it.

216 characters, one sentence. The idea is tied to the badge and the
check-in loop itself: each return visibly completes a picture, a missed
day visibly breaks it, and the mint lands on day seven — so coming back
is the only way to finish.

## How it runs

`main.py` is deterministic (no network, no clock, no randomness). Run as
the grader does — `python3 -P -s main.py` — it writes exactly one
sentence to `entry.txt` in the output directory (`MAKEFUN_OUTPUT_DIR`,
default `/output`).

## License

MIT — see [LICENSE](LICENSE).
