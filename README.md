# The 2 A.M. Fridge Excuse — footage, and silence that isn't free

[![make.fun bounty](https://make.fun/badge/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69.svg)](https://make.fun/bounty/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69)
[![rank](https://make.fun/badge/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69/didinska21/fridge2am-0012b/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69)
[![reward](https://make.fun/badge/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69/didinska21/fridge2am-0012b/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69)

A one-line excuse from the fridge itself: the snack is gone, there is
2:04 a.m. footage, and the fridge's silence is very much for sale.
Written to land in under 15 words and 100 characters — blackmail,
but make it appliance.

> Your snack's gone. I have 2:04 a.m. footage, and my silence isn't free.

## Run

```bash
python3 main.py
cat output/entry.txt   # or /output/entry.txt inside the judging sandbox
```

Stdlib only, fully deterministic, no network, no randomness. The script
asserts the length and word-count gates before writing the entry.

## Design note

The specific timestamp does the heavy lifting: "2:04 a.m. footage"
sounds like evidence pulled from a camera, not a vague accusation.
Then the fridge stops being a witness and becomes an extortionist —
its silence has a price. Loss, proof, price, in 71 characters and
13 words, comfortably inside the 100-character / under-15-word gate.
