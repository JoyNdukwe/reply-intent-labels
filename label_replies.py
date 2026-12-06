"""Label every email reply with a buying-intent label using a free OpenRouter model.

Reads OPENROUTER_API_KEY from .env (never printed). Sends replies in batches so the
whole file fits inside OpenRouter's free-tier daily request limit. Resumable: replies
already in the output file are skipped on a rerun.

Usage:
  python label_replies.py replies.csv reply_intent_labels.csv --limit 20   (test on the first 20)
  python label_replies.py replies.csv reply_intent_labels.csv              (label everything left)
  Optional: --models id1,id2  to choose free models.
Replies that fail are written to failed_replies.csv. Running the same command again
retries only the failed or missing replies, never the ones already labeled.
"""
import csv, json, os, re, sys, time, urllib.request, urllib.error

LABELS = ["ready_to_buy", "evaluating", "wrong_contact", "not_now", "not_interested"]
BATCH = 20
DEFAULT_MODELS = ["meta-llama/llama-3.3-70b-instruct:free",
                  "deepseek/deepseek-chat-v3.1:free",
                  "qwen/qwen3-235b-a22b:free"]

def load_key():
    for line in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env"), encoding="utf-8-sig"):
        line = line.strip()
        if line.startswith("OPENROUTER_API_KEY="):
            k = line.split("=", 1)[1].strip().strip('"').strip("'")
            if k and not k.startswith("paste"):
                return k
    sys.exit("OPENROUTER_API_KEY is missing from .env")

def build_prompt(note, batch):
    items = "\n".join(json.dumps({"reply_id": r["reply_id"], "domain_type": r["domain_type"],
                                  "subject": r["reply_subject"], "body": r["reply_body"]})
                      for r in batch)
    return (f"You label replies to B2B sales emails for Notion team plans.\n\n"
            f"LABEL DEFINITIONS AND TIE-BREAK RULES:\n{note}\n\n"
            f"Label each reply below with exactly one of: {', '.join(LABELS)}.\n"
            f"Give a reason of at most 20 words that quotes or points to the words that decided it.\n"
            f"Set do_not_contact to true only if the sender asks to be removed, unsubscribed or to stop being emailed.\n"
            f"Return ONLY a JSON array, one object per reply, in the same order: "
            f'[{{"reply_id": "...", "label": "...", "do_not_contact": false, "reason": "..."}}]\n\nREPLIES:\n{items}')

def call(key, model, prompt):
    body = json.dumps({"model": model, "temperature": 0,
                       "messages": [{"role": "user", "content": prompt}]}).encode()
    req = urllib.request.Request("https://openrouter.ai/api/v1/chat/completions", data=body,
        headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json",
                 "X-Title": "reply-intent-labels"})
    with urllib.request.urlopen(req, timeout=180) as resp:
        data = json.load(resp)
    if "choices" not in data:
        raise RuntimeError(str(data.get("error", data))[:300])
    text = data["choices"][0]["message"]["content"] or ""
    m = re.search(r"\[.*\]", text, re.S)
    if not m:
        raise ValueError("no JSON array in model output")
    return json.loads(m.group(0))

def main():
    args = sys.argv[1:]
    limit, models = None, DEFAULT_MODELS
    if "--limit" in args:
        i = args.index("--limit"); limit = int(args[i + 1]); del args[i:i + 2]
    if "--models" in args:
        i = args.index("--models"); models = args[i + 1].split(","); del args[i:i + 2]
    src, out = args[0], args[1]
    failed_path = os.path.join(os.path.dirname(os.path.abspath(out)), "failed_replies.csv")
    assert all(m.endswith(":free") for m in models), "only free models allowed"
    key = load_key()
    note = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "LABELS.md"), encoding="utf-8").read()
    rows = list(csv.DictReader(open(src, encoding="utf-8")))
    done = {}
    if os.path.exists(out):
        done = {r["reply_id"]: r for r in csv.DictReader(open(out, encoding="utf-8"))}
    if limit:
        rows = rows[:limit]
    todo = [r for r in rows if r["reply_id"] not in done]
    failed = []
    print(f"{len(rows)} replies, {len(done)} already labeled, {len(todo)} to go")
    fields = list(rows[0].keys()) + ["intent_label", "do_not_contact", "intent_reason", "model"]
    new_file = not os.path.exists(out)
    f = open(out, "a", newline="", encoding="utf-8")
    w = csv.DictWriter(f, fieldnames=fields)
    if new_file:
        w.writeheader()
    for i in range(0, len(todo), BATCH):
        batch = todo[i:i + BATCH]
        ids = {r["reply_id"] for r in batch}
        result = None
        for attempt in range(6):
            model = models[attempt % len(models)]
            try:
                got = call(key, model, build_prompt(note, batch))
                got = {g["reply_id"]: g for g in got if isinstance(g, dict) and g.get("label") in LABELS}
                if set(got) >= ids:
                    result = (got, model); break
                print(f"  batch {i//BATCH+1}: {model} returned {len(set(got)&ids)}/{len(ids)} valid, retrying")
            except urllib.error.HTTPError as e:
                print(f"  batch {i//BATCH+1}: {model} HTTP {e.code}, retrying")
                time.sleep(20 if e.code == 429 else 5)
            except Exception as e:
                print(f"  batch {i//BATCH+1}: {model} {type(e).__name__}: {str(e)[:120]}, retrying")
                time.sleep(5)
        if not result:
            print(f"batch {i//BATCH+1} FAILED; added to the failed list")
            failed.extend(batch)
            continue
        got, model = result
        for r in batch:
            g = got[r["reply_id"]]
            w.writerow({**r, "intent_label": g["label"],
                        "do_not_contact": str(g.get("do_not_contact")).lower() == "true", "intent_reason": str(g.get("reason", "")).strip(), "model": model})
        f.flush()
        print(f"batch {i//BATCH+1}/{(len(todo)+BATCH-1)//BATCH} done with {model}")
        time.sleep(4)
    f.close()
    with open(failed_path, "w", newline="", encoding="utf-8") as ff:
        fw = csv.writer(ff); fw.writerow(["reply_id", "reply_body"])
        for r in failed:
            fw.writerow([r["reply_id"], r["reply_body"]])
    print(f"Done. Labeled {len(todo) - len(failed)} new replies. Failed: {len(failed)} "
          f"(listed in failed_replies.csv; run the same command again to retry them).")

if __name__ == "__main__":
    main()
