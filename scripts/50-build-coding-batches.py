#!/usr/bin/env python3
"""Cut the retrieved full texts into coding batches.

Input: coding/fulltext/integrity-passed.json (papers whose extracted text is
the right paper) restricted to the full-text sample. Exports each paper's text
to data/text/<id>.txt and groups papers into batches balanced by text length,
so no coder is handed more than it can read. Papers already in a batch keep
their batch: re-running after more texts are retrieved only adds batches.

Run:  python3 scripts/50-build-coding-batches.py
"""
import glob, json, os, pathlib, subprocess

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "coding" / "coding"
(OUT / "batches").mkdir(parents=True, exist_ok=True)
(OUT / "codes").mkdir(parents=True, exist_ok=True)
os.environ["PHD_ENV"] = str(ROOT / "phd.env"); os.environ["EPT_DATA"] = str(ROOT / "data")
BUDGET = 330_000   # characters of paper text per batch

sample = json.load(open(ROOT / "coding" / "fulltext" / "sample-summary.json"))
extra = ROOT / "coding" / "fulltext" / "extra-ids.json"          # snowballed papers, when present
wanted = set(sample["threat_ids"]) | set(sample["miss_ids"]) | (set(json.load(open(extra))) if extra.exists() else set())
passed = set(json.load(open(ROOT / "coding" / "fulltext" / "integrity-passed.json"))) & wanted
meta = {r["id"]: r for r in json.load(open(ROOT / "coding" / "scope-kept.json"))}

done = set()
n = 0
for f in glob.glob(str(OUT / "batches" / "code-*.json")):
    n = max(n, int(pathlib.Path(f).stem.split("-")[1]))
    done |= {p["paper_id"] for p in json.load(open(f))["papers"]}

items = []
for pid in sorted(passed - done):
    r = subprocess.run(["phd", "paper", "export-text", "-id", str(pid)], capture_output=True, text=True)
    path = json.loads(r.stdout)["path"]
    items.append({"paper_id": pid, "title": meta[pid]["title"], "year": meta[pid]["year"],
                  "text_path": path, "chars": os.path.getsize(path)})
items.sort(key=lambda x: -x["chars"])
batches = []
for it in items:   # first-fit decreasing
    for b in batches:
        if sum(x["chars"] for x in b) + it["chars"] <= BUDGET and len(b) < 5:
            b.append(it); break
    else:
        batches.append([it])
for b in batches:
    n += 1
    json.dump({"batch": "%03d" % n, "papers": b}, open(OUT / "batches" / ("code-%03d.json" % n), "w"), indent=1)
print("%d new papers in %d new batches; %d papers already batched" % (len(items), len(batches), len(done)))
