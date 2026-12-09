#!/usr/bin/env python3
"""Checks that the text stored for each paper is that paper's text.

A coder given the wrong paper produces a perfectly well-formed coding of the
wrong thing, and nothing downstream can tell. This surfaced during coding: the
batch for paper 22274 ("Keeping an Eye on AI: A Framework for Effective Human
Oversight") carried the full text of paper 21458 ("Conversational AI-Powered
Design"), because a download resolved to the wrong document.

The check is title-against-text: take the record's title, keep its content
words, and require enough of them to appear in the paper's first pages. A real
paper states its own title on page one. Papers that fail are quarantined, not
silently dropped, and are reported in the flow as retrieved-but-unusable.
"""
import json, os, pathlib, re, sqlite3, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
HERE = ROOT / "coding" / "fulltext"
HERE.mkdir(parents=True, exist_ok=True)
os.environ["PHD_ENV"] = str(ROOT / "phd.env")
os.environ["EPT_DATA"] = str(ROOT / "data")
    if _line.startswith("export "):
        _k, _, _v = _line[len("export "):].partition("=")
        os.environ[_k] = os.path.expandvars(_v.strip().strip('"'))
DB = pathlib.Path(os.environ["EPT_DATA"]) / "phd.sqlite"
STOP = set("the a an of and for in on to with by from is are we this that using use "
           "based study new towards toward its their our how what when case via".split())
THRESHOLD = 0.60      # share of a title's content words that must appear


def words(s):
    return [w for w in re.findall(r"[a-z][a-z0-9-]{2,}", (s or "").lower()) if w not in STOP]


def main():
    ids = json.loads((HERE / "fulltext-retrieved.json").read_text())
    con = sqlite3.connect(DB)
    meta = {r["id"]: r for r in json.loads((ROOT / "coding" / "scope-kept.json").read_text())}

    ok, bad = [], []
    for pid in ids:
        rows = con.execute(
            "SELECT text FROM paper_pages WHERE paper_id = ? AND page_number <= 3 "
            "ORDER BY page_number", (pid,)).fetchall()
        head = " ".join((r[0] or "") for r in rows).lower()
        head = re.sub(r"[^a-z0-9 -]+", " ", head)
        tw = words(meta.get(pid, {}).get("title"))
        if not tw:
            bad.append({"paper_id": pid, "reason": "no title recorded", "hit_rate": None})
            continue
        hits = sum(1 for w in tw if w in head)
        rate = hits / len(tw)
        (ok if rate >= THRESHOLD else bad).append(
            {"paper_id": pid, "title": (meta.get(pid, {}).get("title") or "")[:110],
             "hit_rate": round(rate, 2), "title_words": len(tw)})

    (HERE / "text-integrity.json").write_text(json.dumps(
        {"threshold": THRESHOLD, "checked": len(ids), "passed": len(ok),
         "failed": len(bad), "failures": bad}, indent=1))
    (HERE / "integrity-passed.json").write_text(
        json.dumps(sorted(r["paper_id"] for r in ok), indent=1))
    print(f"checked {len(ids)}  passed {len(ok)}  FAILED {len(bad)}")
    for b in sorted(bad, key=lambda b: b["hit_rate"] if b["hit_rate"] is not None else -1)[:25]:
        print(f"   {b['paper_id']}  rate={b['hit_rate']}  {b.get('title','')[:80]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
