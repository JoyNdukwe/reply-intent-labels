# Reply intent labels: Q3 2026 outbound email replies

Every one of the 840 replies to last quarter's outbound sales emails, labeled by how ready the sender is to buy. Built for the Zero University GTM Engineering Lab; the next stage uses these labels to rank accounts for reps.

## Files

| File | What it is |
|---|---|
| `LABELS.md` | The labeling guide: what each of the team's five labels means, examples, and tie-break rules. |
| `reply_intent_labels.csv` | All 840 replies with `intent_label`, `do_not_contact`, `intent_reason` and the `model` that labeled it. |
| `label_replies.py` | The script that sent each reply plus the guide to a free OpenRouter model and saved the answers. |

## Labels

`ready_to_buy`, `evaluating`, `wrong_contact`, `not_now`, `not_interested`. Replies asking to be removed are `not_interested` with `do_not_contact = true`, so reps never contact them.

## How it was made

1. Read all 840 replies and wrote the labeling guide (`LABELS.md`).
2. Stored the OpenRouter key in a local `.env` file, which `.gitignore` keeps off GitHub.
3. Tested the script on the first 20 replies and spot checked the labels.
4. Labeled all 840 with a free OpenRouter model (`nvidia/nemotron-3-ultra-550b-a55b:free`), 20 replies per request. None failed, so no rerun was needed.
5. Checked every row: all 840 reply IDs present once, reply text unchanged, only the five allowed labels, every reply that asks to unsubscribe or be removed flagged `do_not_contact`. One reply (RPL-0042, "no need to follow up") had been flagged `do_not_contact` without a removal request; it was set to false to match the guide and the 28 identical replies.

## Results

| Label | Replies |
|---|---|
| `not_now` | 271 |
| `evaluating` | 198 |
| `not_interested` | 193 |
| `wrong_contact` | 112 |
| `ready_to_buy` | 66 |
| **Total** | **840** |

89 replies are `do_not_contact = true`.
