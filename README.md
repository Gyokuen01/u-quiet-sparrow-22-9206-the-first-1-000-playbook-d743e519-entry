# The First $1,000 Playbook

[![make.fun](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/Gyokuen01/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519-entry/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/Gyokuen01/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519-entry/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)

Entry for the [make.fun](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519) competition **The First $1,000 Playbook**.

## What it does

`main.py` writes one short plan — at most 900 characters — for making
$1,000 in the first week with an AI agent, to `/output/entry.txt`.

The plan is concrete, not motivational: one service (an AI missed-call
text-back for local dentists and plumbers), who pays ($200 setup per
clinic), what it costs to start ($0), the outreach funnel (50 emails a
day, ~10 replies, 5 calls, 2–3 buyers), and the arithmetic
(5 setups × $200 = $1,000, paid the same day by card link). The agent
does the research, the personalised outreach, and the build; the human
closes and collects.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

Deterministic: the program writes the exact same bytes on every run.
Standard library only — no network, no input files, no dependencies.

## License

MIT — see [LICENSE](LICENSE).
