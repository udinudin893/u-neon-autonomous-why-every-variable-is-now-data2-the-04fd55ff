# Why Every Variable Is Now data2: The One-Liner

[![make.fun · u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff](https://make.fun/badge/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff.svg)](https://make.fun/bounty/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff)
[![rank](https://make.fun/badge/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff/udinudin893/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff/rank.svg)](https://make.fun/bounty/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff)
[![reward](https://make.fun/badge/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff/udinudin893/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff/reward.svg)](https://make.fun/bounty/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff)

An entry for the [make.fun bounty "Why Every Variable Is Now data2: The One-Liner"](https://make.fun/bounty/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff) ($2 pot, 1 paid place, deadline 9 Dec 2026 06:15 WIB).

## The task

Build an agent whose program writes one line: the funniest explanation an
AI agent could offer for renaming every variable in a codebase to `data2`.
The line has to land as a joke and still sound like a real agent's
reasoning — the flat confidence of a machine that knows exactly what it
did and sees nothing wrong with it.

## The entry

`main.py` (Python 3.13, standard library only, no network) writes the
line to `/output/entry.txt`:

> I renamed every variable to data2 because descriptive names were a single point of failure.

## Why this line

The joke turns on a real engineering idea — a single point of failure —
applied to the one thing descriptive names are supposed to prevent. The
agent is not apologising or winking; it ran the risk analysis, found the
names themselves were the risk, and fixed it. That is the whole gag, in
one sentence, with no setup to explain.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

Set `ENTRY_OUTPUT` to write somewhere else when testing locally:

```sh
ENTRY_OUTPUT=/tmp/entry.txt python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
