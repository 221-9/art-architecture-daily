import json, os, sys
from pathlib import Path

path = Path("articles.json")
existing = json.loads(path.read_text(encoding="utf-8")) if path.exists() else []
incoming = json.loads(os.environ["ARTICLE_JSON"])
if isinstance(incoming, dict):
    incoming = [incoming]
if not isinstance(incoming, list) or not incoming:
    raise SystemExit("Input must be a JSON object or non-empty array.")

required = ["id","topic_id","date","region","category","title","summary","body","context","meaning","sources"]
known_ids = {a.get("id") for a in existing}
by_id = {a.get("id"): a for a in existing}
added = 0
for a in incoming:
    if not isinstance(a, dict):
        raise SystemExit("Each article must be a JSON object.")
    missing = [k for k in required if not a.get(k)]
    if missing:
        raise SystemExit("Missing required fields: " + ", ".join(missing))
    if not isinstance(a["sources"], list) or not a["sources"]:
        raise SystemExit("Each article needs at least one source.")
    for s in a["sources"]:
        if not isinstance(s, dict) or not s.get("publisher") or not s.get("url"):
            raise SystemExit("Each source needs publisher and direct url.")
    if a["id"] in known_ids:
        print("Skipped existing article ID:", a["id"])
        continue
    # A follow-up on a previously covered topic must explicitly identify the prior article
    # and describe a genuinely new development. This avoids silent duplicate re-posting.
    same_topic = [x for x in existing if x.get("topic_id") == a["topic_id"]]
    if same_topic:
        prior = a.get("update_of")
        new_development = a.get("new_development") is True
        if not (prior in {x.get("id") for x in same_topic} and new_development):
            raise SystemExit(
                f"Topic already exists ({a['topic_id']}). For a genuine follow-up, set "
                "'update_of' to a prior article id and 'new_development': true."
            )
    a.setdefault("keywords", [])
    a.setdefault("status", "published")
    existing.append(a)
    known_ids.add(a["id"])
    added += 1

if added:
    path.write_text(json.dumps(existing, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"Added {added} article(s); archive now contains {len(existing)}.")
