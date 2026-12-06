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
4. Labeled all 840 with free OpenRouter models (`:free` only), 20 replies per request, then reran only the replies that failed.
