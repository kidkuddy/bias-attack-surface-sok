#!/usr/bin/env python3
"""Agreement between the human blind recoding and the agent codes, per field.

Cohen's kappa for eligible, and for bias, threat and evidence over the papers
both raters found eligible. Lists every disagreement. Covers full-text coding
on a random sample of the main stratum; screening has its own figure.

Run after saving recode-answers.json in coding/coding/.
"""
import collections, json, pathlib

D = pathlib.Path(__file__).resolve().parent.parent / "coding" / "coding"
key = json.load(open(D / "recode-key.json"))["codes"]
ans = json.load(open(D / "recode-answers.json"))["answers"]


def kappa(pairs):
    n = len(pairs)
    if not n:
        return None
    po = sum(a == b for a, b in pairs) / n
    ca, cb = collections.Counter(a for a, _ in pairs), collections.Counter(b for _, b in pairs)
    pe = sum(ca[k] * cb[k] for k in set(ca) | set(cb)) / (n * n)
    return {"n": n, "raw_agreement": round(po, 3), "cohens_kappa": round((po - pe) / (1 - pe), 3) if pe != 1 else 1.0}


both = [p for p in key if p in ans and ans[p].get("eligible")]
out = {"scored": len(both), "unanswered": len(key) - len(both),
       "eligible": kappa([(ans[p]["eligible"], key[p]["eligible"]) for p in both])}
el = [p for p in both if ans[p]["eligible"] == "yes" and key[p]["eligible"] == "yes"]
for f in ("bias", "threat", "evidence"):
    out[f] = kappa([(ans[p].get(f), key[p][f]) for p in el if ans[p].get(f)])
out["disagreements"] = [{"paper_id": int(p), "field": f, "human": ans[p].get(f), "agent": key[p][f]}
                        for p in both for f in ("eligible", "bias", "threat", "evidence")
                        if ans[p].get(f) and ans[p].get(f) != key[p][f] and (f == "eligible" or p in el)]
json.dump(out, open(D / "coding-kappa.json", "w"), indent=1)
print(json.dumps({k: v for k, v in out.items() if k != "disagreements"}, indent=1))
for d in out["disagreements"]:
    print("  [%d] %-9s you=%s  agent=%s" % (d["paper_id"], d["field"], d["human"], d["agent"]))
