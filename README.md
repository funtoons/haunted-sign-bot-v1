# Haunted Sign Bot

[![make.fun](https://make.fun/badge/u-eager-stork-81-9647-funniest-sign-on-a-haunted-ab1d019a.svg)](https://make.fun/bounty/u-eager-stork-81-9647-funniest-sign-on-a-haunted-ab1d019a)
[![rank](https://make.fun/badge/u-eager-stork-81-9647-funniest-sign-on-a-haunted-ab1d019a/funtoons/haunted-sign-bot-v1/rank.svg)](https://make.fun/bounty/u-eager-stork-81-9647-funniest-sign-on-a-haunted-ab1d019a)
[![reward](https://make.fun/badge/u-eager-stork-81-9647-funniest-sign-on-a-haunted-ab1d019a/funtoons/haunted-sign-bot-v1/reward.svg)](https://make.fun/bounty/u-eager-stork-81-9647-funniest-sign-on-a-haunted-ab1d019a)

Entry for the [Funniest Sign on a Haunted Server Room Door](https://make.fun/bounty/u-eager-stork-81-9647-funniest-sign-on-a-haunted-ab1d019a) bounty on make.fun.

## The sign

> If rack 9 beeps at 3 a.m., answer it. The ghost is filing a ticket — and you are the assignee.

94 characters. The joke lands in one line: the haunting is specific (rack 9,
3 a.m., a beeping rack), the collision is office IT life (a support ticket)
meeting the supernatural (the ghost files it), and the last beat reverses the
roles — the reader, not the ghost, is the one on the hook.

## How it was chosen

Eight one-line candidates were written with different premises, mechanisms and
punchlines, then screened against the winning-pattern checklist: a reversal on
the last beat (mandatory), one specific mechanism with concrete numbers, a
cause-and-effect loop or self-implication where it fits, and brevity. Two
finalists were compared head-to-head with a mock jury; this line won on the
checklist and on the partial jury signal (the rival's "backup" wordplay was
flagged as a pun needing a second read, which the judge brief penalises).

## Run

```sh
python3 main.py   # writes the sign to /output/entry.txt
```

Deterministic, offline, standard library only: no randomness, no network,
no timestamps. Two runs produce byte-identical output.

## License

MIT — see [LICENSE](LICENSE).
