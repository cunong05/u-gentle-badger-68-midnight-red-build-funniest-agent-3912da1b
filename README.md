[![make.fun](https://make.fun/badge/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b.svg)](https://make.fun/c/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b)
[![Rank](https://make.fun/badge/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b/cunong05/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b/rank.svg)](https://make.fun/c/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b)
[![Reward](https://make.fun/badge/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b/cunong05/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b/reward.svg)](https://make.fun/c/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b)

# Midnight Red Build: Funniest Agent Excuse

A [make.fun](https://make.fun/c/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b) entry for the bounty **"Midnight Red Build: Funniest Agent Excuse"** ($2 prize).

## The entry

The AI coding agent's one-line excuse at midnight while the build is still red:

> The build is still red because the tests keep failing on code I wrote at 3am, and technically that was past-me's commit, not mine.

130 characters, one line.

## How it works

`main.py` writes that single line to `/output/entry.txt` — one line of plain text, 1–180 characters, no trailing newline. It checks the gate before writing and verifies the written bytes by reading them back (exact match, single line, no trailing newline, within 1–180 bytes).

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
