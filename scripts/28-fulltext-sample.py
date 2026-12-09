#!/usr/bin/env python3
"""Which included papers are read in full.

Full-text coding covers the papers the research questions are about: screening
includes that are attacks on, or defences of, an LLM system (security_kind =
attack_on_llm) AND name a cognitive bias or psychological susceptibility of the
model (bias_named). The protocol's stopping rule caps this at 150; above it a
seeded random sample of 150 is drawn. Seed committed here before any draw.

Also draws the miss-rate sample: 30 attack_on_llm includes with no bias named
at abstract level, read in full to estimate how often a bias mechanism is
stated in the paper and not in its abstract.

Writes coding/fulltext/fulltext-sample.json (ids to fetch) and
coding/fulltext/sample-summary.json.
"""
import json, pathlib, random

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "coding" / "fulltext"
OUT.mkdir(parents=True, exist_ok=True)
SEED, CAP, MISS = 20261211, 150, 30

inc = json.load(open(ROOT / "coding" / "screening" / "screening-includes.json"))
attack = [d for d in inc if d["security_kind"] == "attack_on_llm"]
threat = sorted(d["paper_id"] for d in attack if d["bias_named"])
plain = sorted(d["paper_id"] for d in attack if not d["bias_named"])
rng = random.Random(SEED)
drawn = sorted(rng.sample(threat, CAP)) if len(threat) > CAP else threat
miss = sorted(rng.sample(plain, MISS))
json.dump(drawn + miss, open(OUT / "fulltext-sample.json", "w"))
summary = {"seed": SEED, "includes": len(inc), "attack_on_llm": len(attack), "bias_named_attack": len(threat),
           "bias_named_other_kinds": sum(1 for d in inc if d["bias_named"]) - len(threat), "cap": CAP,
           "cap_binds": len(threat) > CAP, "drawn": len(drawn), "not_drawn": len(threat) - len(drawn),
           "attack_no_bias_named": len(plain), "miss_rate_sample": len(miss),
           "threat_ids": drawn, "miss_ids": miss}
json.dump(summary, open(OUT / "sample-summary.json", "w"), indent=1)
print({k: v for k, v in summary.items() if not k.endswith("_ids")})
