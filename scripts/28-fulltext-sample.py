#!/usr/bin/env python3
"""Which included papers are read in full.

Every screening include whose abstract shows a threat link (threat_signal) is a
candidate. The protocol's stopping rule caps full-text coding at 150: above
that, a seeded random sample of 150 is drawn. Seed committed here before the
draw. Also draws the miss-rate sample: 30 includes with no threat signal, read
in full to estimate how many threat links abstract-level screening misses.

Writes coding/fulltext/fulltext-sample.json (ids to fetch) and
coding/fulltext/sample-summary.json.
"""
import json, pathlib, random

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "coding" / "fulltext"
OUT.mkdir(parents=True, exist_ok=True)
SEED, CAP, MISS = 20261210, 150, 30

inc = json.load(open(ROOT / "coding" / "screening" / "screening-includes.json"))
threat = sorted(d["paper_id"] for d in inc if d["threat_signal"])
plain = sorted(d["paper_id"] for d in inc if not d["threat_signal"])
rng = random.Random(SEED)
drawn = sorted(rng.sample(threat, CAP)) if len(threat) > CAP else threat
miss = sorted(rng.sample(plain, MISS))
json.dump(drawn + miss, open(OUT / "fulltext-sample.json", "w"))
summary = {"seed": SEED, "includes": len(inc), "threat_signal": len(threat), "cap": CAP,
           "cap_binds": len(threat) > CAP, "drawn_threat": len(drawn), "not_drawn_threat": len(threat) - len(drawn),
           "no_threat_signal": len(plain), "miss_rate_sample": len(miss),
           "threat_ids": drawn, "miss_ids": miss}
json.dump(summary, open(OUT / "sample-summary.json", "w"), indent=1)
print({k: v for k, v in summary.items() if not k.endswith("_ids")})
