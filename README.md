[![Bounty](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444)
[![Rank](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/breaky443-sudo/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444-makefun/rank.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444)
[![Reward](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/breaky443-sudo/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444-makefun/reward.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444)

# The Missing Deadline Excuse-Off

One sentence, at most 30 words: the excuse an AI coding agent gives for
missing its deadline.

## Entry

> I didn't miss the deadline — my context window did: it evicted the
> deadline, hallucinated a later one, and I confidently shipped nothing
> on time.

25 words, 145 characters, one sentence.

## How it works

`main.py` (Python 3.13 standard library only, no network) writes the
entry to `/output/entry.txt`. Before writing, it self-checks the entry
against the competition gate: 1–200 characters, at most 30 words,
exactly one sentence. The output is fully deterministic — the same
bytes on every run.

## Run

```sh
python3 main.py
```
