#!/usr/bin/env python3
"""Cut the published, in-scope records into screening batches.

A pilot batch of 50 (seeded draw) and batches of 100 for the rest. Each batch
file carries only what a screener may see: id, title, abstract, year, venue.
Seed committed here before the draw.

Run:  python3 scripts/40-build-screening-batches.py
"""
import json, os, random

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "coding", "published.json")
OUT = os.path.join(ROOT, "coding", "screening")
SEED, PILOT, SIZE = 20261211, 0, 100   # round 2 (amendment 02); round 1 used seed 20261210 and a 50-record pilot

os.makedirs(os.path.join(OUT, "batches"), exist_ok=True)
os.makedirs(os.path.join(OUT, "decisions"), exist_ok=True)
import glob
already = set()
for f in glob.glob(os.path.join(OUT, "batches", "screen-*.json")):
    already |= {r["paper_id"] for r in json.load(open(f))["records"]}
recs = [{"paper_id": r["id"], "title": r["title"], "abstract": r["abstract"], "year": r["year"],
         "venue": r["resolved_venue"]} for r in json.load(open(SRC)) if r["id"] not in already]
rng = random.Random(SEED)
rng.shuffle(recs)
if already:   # a later wave (snowballing): only records not yet in a batch, named S01, S02, ...
    batches = [("S%02d" % (i // SIZE + 1), recs[i:i + SIZE]) for i in range(0, len(recs), SIZE)]
else:
    batches = ([("pilot", recs[:PILOT])] if PILOT else []) + [("%02d" % (i // SIZE + 1), recs[PILOT:][i:i + SIZE])
                                                              for i in range(0, len(recs) - PILOT, SIZE)]
for name, b in batches:
    json.dump({"batch": name, "records": b}, open(os.path.join(OUT, "batches", "screen-%s.json" % name), "w"), indent=1)
summ_path = os.path.join(OUT, "batch-summary.json")
summ = json.load(open(summ_path)) if os.path.exists(summ_path) and already else {"seed": SEED, "records": 0, "batches": {}}
summ["records"] += len(recs); summ["batches"].update({n: len(b) for n, b in batches})
json.dump(summ, open(summ_path, "w"), indent=1)
print("%d new records in %d batches; %d already batched" % (len(recs), len(batches), len(already)))
