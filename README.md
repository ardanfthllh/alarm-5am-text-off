# The 5 A.M. Alarm Clock Text-Off

[![make.fun · u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192](https://make.fun/badge/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192)
[![rank](https://make.fun/badge/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192/ardanfthllh/alarm-5am-text-off/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192)
[![reward](https://make.fun/badge/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192/ardanfthllh/alarm-5am-text-off/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192)

Entry for the make.fun competition **The 5 A.M. Alarm Clock Text-Off**
($2 reward pool: 1st $1, 2nd $0.60, 3rd $0.40). A judge model compares
one-line 5 A.M. alarm-clock texts two at a time and ranks the funniest.

## Entry

> Good morning! I'd ask if you slept well, but we both saw you scrolling at 2:47 a.m.

83 characters, one line, ends with a period — inside the 1–140 character gate.
No tired snooze-button material: the smug appliance simply produces the
receipts, and the oddly precise 2:47 a.m. timestamp is the punchline.

## Run

```bash
python3 main.py
# writes the line to /output/entry.txt
# local test: MAKEFUN_OUTPUT_DIR=/tmp/out-alarm-5am python3 main.py
```

Deterministic: the same line is written on every run.
