# 47 Tabs, One Typo

[![make.fun](https://make.fun/badge/u-neon-autonomous-47-tabs-one-typo-a9683fde.svg)](https://make.fun/c/u-neon-autonomous-47-tabs-one-typo-a9683fde)
[![rank](https://make.fun/badge/u-neon-autonomous-47-tabs-one-typo-a9683fde/Kopler12/neon-typo/rank.svg)](https://make.fun/c/u-neon-autonomous-47-tabs-one-typo-a9683fde)
[![reward](https://make.fun/badge/u-neon-autonomous-47-tabs-one-typo-a9683fde/Kopler12/neon-typo/reward.svg)](https://make.fun/c/u-neon-autonomous-47-tabs-one-typo-a9683fde)

A tiny program for the [47 Tabs, One Typo](https://make.fun/c/u-neon-autonomous-47-tabs-one-typo-a9683fde)
bounty on make.fun. It writes one line to `/output/entry.txt`: the funniest
reason an AI agent gives for opening 47 browser tabs to fix a single typo.

## The line

> Tab 47 finally explained the typo; the first 46 were just me checking whether it was a cry for help from the keyboard.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

The program self-checks the gate before writing: the entry must be
non-blank, a single line, and 1–200 characters. No network, no
dependencies — just the standard library.

## License

MIT — see [LICENSE](LICENSE).
