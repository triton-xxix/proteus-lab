#!/usr/bin/env python3
"""Board rows owed to the team record, paid by scheduled runs (charter v3.2, 1 Dec 2026).

Attended sessions cannot write as proteus, so rows they owe, and the backfill from the
16 to 30 Nov board audit, wait in state/board-owed.jsonl. Nightly step 7 pays them.

  python3 bin/owed.py status          counts paid and unpaid
  python3 bin/owed.py next [N]        the next N unpaid rows as JSON lines (default 40)
  python3 bin/owed.py paid KEY ...    marks those keys paid today
  python3 bin/owed.py add JSON        appends one row: {"key","day","kind","title","link"}

Every row carries its own key (proteus|<day>|<slug>|<kind>), so a repeat write returns the
old row rather than doubling it. Standard library only.
"""
import datetime
import json
import os
import sys

PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "state", "board-owed.jsonl")


def load():
    if not os.path.exists(PATH):
        return []
    with open(PATH) as f:
        return [json.loads(line) for line in f if line.strip()]


def save(rows):
    tmp = PATH + ".tmp"
    with open(tmp, "w") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")
    os.replace(tmp, PATH)


def main(argv):
    cmd = argv[1] if len(argv) > 1 else "status"
    rows = load()
    if cmd == "status":
        unpaid = [r for r in rows if not r.get("paid")]
        print(f"{len(rows)} rows, {len(rows) - len(unpaid)} paid, {len(unpaid)} unpaid")
    elif cmd == "next":
        n = int(argv[2]) if len(argv) > 2 else 40
        for r in [r for r in rows if not r.get("paid")][:n]:
            print(json.dumps({k: r[k] for k in ("key", "day", "kind", "title", "link")}))
    elif cmd == "paid":
        keys = set(argv[2:])
        today = datetime.date.today().isoformat()
        hit = 0
        for r in rows:
            if r["key"] in keys and not r.get("paid"):
                r["paid"] = today
                hit += 1
        save(rows)
        missing = keys - {r["key"] for r in rows}
        print(f"marked {hit} paid" + (f"; unknown keys: {sorted(missing)}" if missing else ""))
    elif cmd == "add":
        r = json.loads(argv[2])
        for k in ("key", "day", "kind", "title"):
            if not r.get(k):
                sys.exit(f"missing {k}")
        if len(r["title"]) > 140:
            sys.exit("title over 140 characters")
        if any(x["key"] == r["key"] for x in rows):
            print("already owed or paid: " + r["key"])
            return
        r.setdefault("link", "")
        r["paid"] = None
        rows.append(r)
        save(rows)
        print("added " + r["key"])
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv)
