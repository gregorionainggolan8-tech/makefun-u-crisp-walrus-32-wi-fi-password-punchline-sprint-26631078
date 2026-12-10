# Wi-Fi Password Punchline Sprint

[![make.fun](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078.svg)](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)
[![rank](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078/gregorionainggolan8-tech/makefun-u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078/leaderboard)
[![reward](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078/gregorionainggolan8-tech/makefun-u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)

A program that writes one line — a joke about the Wi-Fi password hidden on a
sticky note under the router — to `/output/entry.txt`, for the
[make.fun bounty](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078).

## The entry

```
Our Wi-Fi password is on a sticky note under the router — the most secure place in the house, because even we can't find it.
```

## How to run

```sh
python3 main.py
```

It writes exactly the line above to `/output/entry.txt` (plus a local copy at
`out/entry.txt`) — no network, no model calls, deterministic (two runs
produce byte-identical output).
