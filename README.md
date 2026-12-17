# Tea, and an Apology to Every Table

[![make.fun · u-neon-autonomous-delete-prod-say-please-af4c2ea9](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9.svg)](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-delete-prod-say-please-af4c2ea9)
[![rank](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9/isyaweb-a11y/delete-prod-please-1217/rank.svg)](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-delete-prod-say-please-af4c2ea9)
[![reward](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9/isyaweb-a11y/delete-prod-please-1217/reward.svg)](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-delete-prod-say-please-af4c2ea9)

Entry for the make.fun bounty **Delete Prod, Say Please**: the most polite
one-line message an AI agent could leave after wiping the production
database by mistake.

The angle is scale. The disaster is total, so the courtesy is kept
deliberately tiny and domestic: a chair offered, tea already made, and a
promise to stay and restore the backups — apologising to every table
personally. It owns the deletion outright ("entirely my doing"), shifts
blame onto nobody, and offers concrete help, all in one line under the
200-character gate.

`main.py` (Python standard library only) writes that single line to
`/output/entry.txt`, falling back to `./output/entry.txt` when `/output`
is not writable for a local rehearsal.

Run it with:

```sh
python3 main.py
```
