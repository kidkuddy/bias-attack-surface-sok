#!/usr/bin/env python3
"""Collects the abstract-level threat codes of the security papers that name no
bias, and applies the provisional values of amendment 04.

About a third of these papers were coded `other`. Two groups account for half
of that and were added as provisional threat values (amendment 04, pending the
first author's decision): poisoning_or_backdoor and adversarial_input_evasion.
The assignment below is by the coder's own `other_what` phrase, not by a new
reading of the abstract; the original code is kept beside it.

Writes coding/abstract-threat/abstract-threat.json and -summary.json.
"""
import collections, glob, json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
D = ROOT / "coding" / "abstract-threat"
PROVISIONAL = (("poisoning_or_backdoor", r"backdoor|poison|trojan|sleeper"),
               ("adversarial_input_evasion", r"adversarial (example|perturb|robust|input|image|attack|patch|suffix)|perturbation|evasion"))
rows = []
for f in sorted(glob.glob(str(D / "codes" / "at-*.json"))):
    for c in json.load(open(f))["codes"]:
        final = c["threat"]
        if final == "other":
            for name, pat in PROVISIONAL:
                if re.search(pat, (c.get("other_what") or "").lower()):
                    final = name; break
        rows.append({"paper_id": c["paper_id"], "threat_as_coded": c["threat"], "other_what": c.get("other_what"), "threat": final})
json.dump(rows, open(D / "abstract-threat.json", "w"), indent=0)
summary = {"papers": len(rows), "as_coded": dict(collections.Counter(r["threat_as_coded"] for r in rows).most_common()),
           "with_provisional_values": dict(collections.Counter(r["threat"] for r in rows).most_common()),
           "still_other": sorted(collections.Counter(r["other_what"] for r in rows if r["threat"] == "other").most_common(40))}
json.dump(summary, open(D / "abstract-threat-summary.json", "w"), indent=1)
print(json.dumps({k: summary[k] for k in ("papers", "with_provisional_values")}, indent=1))
