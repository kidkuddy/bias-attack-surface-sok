#!/usr/bin/env python3
"""Computes Cohen's kappa between the human blind screen and the agent screen.

Run after screen-sheet.md is filled in. Reports kappa with its interpretation,
the raw agreement, the confusion matrix, and the disagreements themselves — a
kappa without the disagreements listed is a number nobody can act on.

What this kappa covers, stated here because the manuscript must state it too:
it is a SCREENING kappa on a stratified sample. It says nothing about threat or
evidence coding, which has its own blind recoding sample, and the strata mean the
marginal rates are not the corpus's own.
"""
import json, pathlib, re, sys, collections

HERE = pathlib.Path(__file__).resolve().parent.parent / "coding" / "screening"
key = json.loads((HERE / "sample-key.json").read_text())
scope = {r["id"]: r for r in json.loads((HERE.parent / "scope-kept.json").read_text())}

# Answers come from whichever instrument was used: the JSON the screening UI
# downloads, or the markdown sheet filled in by hand. Same sample either way.
human = {}
answers = HERE / "screen-answers.json"
if answers.exists():
    human = {int(k): v for k, v in json.loads(answers.read_text())["answers"].items()}
    source = "screen-answers.json (UI)"
else:
    sheet = (HERE / "screen-sheet.md").read_text()
    for block in sheet.split("## ")[1:]:
        pid = int(re.search(r"\[(\d+)\]", block).group(1))
        m = re.search(r"\*\*Answer:\*\*\s*`?\s*([IEie])\b", block)
        if m:
            human[pid] = "include" if m.group(1).lower() == "i" else "exclude"
    source = "screen-sheet.md (markdown)"

agent = {int(k): v for k, v in key["decisions"].items()}
both = sorted(set(human) & set(agent))
if not both:
    sys.exit("no answers found — fill in the UI and save screen-answers.json here, "
             "or write I/E on the Answer lines in screen-sheet.md")
missing = sorted(set(agent) - set(human))

m = collections.Counter((human[p], agent[p]) for p in both)
n = len(both)
po = sum(m[(c, c)] for c in ("include", "exclude")) / n
hm = collections.Counter(human[p] for p in both)
am = collections.Counter(agent[p] for p in both)
pe = sum(hm[c] * am[c] for c in ("include", "exclude")) / (n * n)
kappa = (po - pe) / (1 - pe) if pe != 1 else 1.0

def band(k):
    for t, label in ((0.81, "almost perfect"), (0.61, "substantial"), (0.41, "moderate"),
                     (0.21, "fair"), (0.0, "slight")):
        if k >= t:
            return label
    return "poor (worse than chance)"

out = {
    "answers_from": source,
    "n_scored": n, "n_unanswered": len(missing),
    "raw_agreement": round(po, 3),
    "expected_agreement": round(pe, 3),
    "cohens_kappa": round(kappa, 3),
    "interpretation": band(kappa),
    "confusion_human_x_agent": {f"{h}|{a}": m[(h, a)]
                                for h in ("include", "exclude") for a in ("include", "exclude")},
    "covers": "screening only, on a stratified sample; says nothing about facet assignment",
    "disagreements": [{"paper_id": p, "human": human[p], "agent": agent[p],
                       "title": scope[p].get("title")}
                      for p in both if human[p] != agent[p]],
}
(HERE / "kappa.json").write_text(json.dumps(out, indent=1))
print(json.dumps({k: v for k, v in out.items() if k != "disagreements"}, indent=1))
print(f"\n{len(out['disagreements'])} disagreements:")
for d in out["disagreements"]:
    print(f"  [{d['paper_id']}] you={d['human']:<8} agent={d['agent']:<8} {(d['title'] or '')[:62]}")
