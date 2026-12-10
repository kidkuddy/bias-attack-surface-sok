#!/usr/bin/env python3
"""Adds the snowballed attack papers that name a bias to the full-text list.

They are read in full under the same rule as the searched papers. The cap of
150 applies to the searched set (147, a census); snowballed papers are an
addition found by a different strategy and are all taken.

Writes coding/fulltext/extra-ids.json and appends the ids to
coding/fulltext/fulltext-sample.json.
"""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
F = ROOT / "coding" / "fulltext"
snow = {r["id"] for r in json.load(open(ROOT / "coding" / "scope-kept.json")) if r["sources"] == ["openalex-snowball"]}
inc = json.load(open(ROOT / "coding" / "screening" / "screening-includes.json"))
extra = sorted(d["paper_id"] for d in inc if d["paper_id"] in snow and d["security_kind"] == "attack_on_llm" and d["bias_named"])
json.dump(extra, open(F / "extra-ids.json", "w"))
sample = json.load(open(F / "fulltext-sample.json"))
json.dump(sample + [p for p in extra if p not in set(sample)], open(F / "fulltext-sample.json", "w"))
print("%d snowballed attack papers naming a bias added to the full-text list" % len(extra))
