#!/usr/bin/env python3
"""Every number and table the paper reports, computed from the study's files.

Writes coding/facts.json, paper/facts.tex (one \\fact... macro per number) and
paper/tables/*.tex. No count is typed into the manuscript; scripts/101-verify.py
recomputes the headline ones from the database by a separate route.

Run:  python3 scripts/100-facts.py
"""
import collections, glob, json, pathlib, re, sqlite3

ROOT = pathlib.Path(__file__).resolve().parent.parent
C = ROOT / "coding"
(ROOT / "paper" / "tables").mkdir(parents=True, exist_ok=True)
J = lambda p: json.load(open(C / p))
F = {}

# ---------- identification
runs = {pathlib.Path(f).stem: json.load(open(f))["providers"][0] for f in glob.glob(str(C / "search-runs" / "*.json"))}
db = {k: v for k, v in runs.items() if not k.startswith("V-")}
ven = {k: v for k, v in runs.items() if k.startswith("V-")}
F["runs_database"], F["runs_venue"] = len(db), len(ven)
F["matched_database"] = sum(v["matched"] for v in db.values())
F["retrieved_database"] = sum(v["found"] for v in db.values())
F["matched_venue"] = sum(v["matched"] for v in ven.values())
F["retrieved_venue"] = sum(v["found"] for v in ven.values())
F["runs_incomplete"] = sum(1 for v in runs.values() if v["found"] != v["matched"])
for q in "AB":
    F["matched_query_%s" % q.lower()] = sum(v["matched"] for k, v in db.items() if k.startswith(q + "-"))
F["venues_searched"] = len(ven)
con = sqlite3.connect(str(ROOT / "data" / "phd.sqlite"))
F["records_distinct_search"] = con.execute("select count(*) from papers where source!='openalex-snowball'").fetchone()[0]

# ---------- scope filter, publication status (search records only; snowball is reported on its own)
kept = J("scope-kept.json")
snow = lambda r: r["sources"] == ["openalex-snowball"]
ks = [r for r in kept if not snow(r)]
F["scope_passed_unique"] = len(ks)
F["scope_dropped"] = F["records_distinct_search"] - sum(1 + len(r["merged_ids"]) for r in ks)
F["duplicates_collapsed"] = sum(len(r["merged_ids"]) for r in ks)
status = {s["id"]: s for s in J("publication-status.json")}
ids_s = {r["id"] for r in ks}
st = collections.Counter(status[i]["status"] for i in ids_s)
F["published"], F["preprint_only"], F["status_unresolved"] = st["published"], st["preprint_only"], st["unresolved"]
vt = collections.Counter(status[i]["venue_type"] for i in ids_s if status[i]["status"] == "published")
F["published_conference"], F["published_journal"], F["published_workshop"] = vt["conference"], vt["journal"], vt["workshop"]

# ---------- screening
dec = {}
for f in glob.glob(str(C / "screening" / "decisions" / "screen-*.json")):
    for d in json.load(open(f))["decisions"]:
        dec[d["paper_id"]] = d
ds = [d for p, d in dec.items() if p in ids_s]
inc = [d for d in ds if d["decision"] == "include"]
F["screened"], F["screen_included"], F["screen_excluded"] = len(ds), len(inc), len(ds) - len(inc)
for k, n in collections.Counter(d["criteria"][0] for d in ds if d["decision"] == "exclude").items():
    F["screen_excluded_%s" % k.lower()] = n
for k, n in collections.Counter(d["security_kind"] for d in inc).items():
    F["kind_%s" % k] = n
F["screen_bias_named"] = sum(1 for d in inc if d["bias_named"])
attack = [d for d in inc if d["security_kind"] == "attack_on_llm"]
F["attack_bias_named"] = sum(1 for d in attack if d["bias_named"])
F["attack_no_bias"] = len(attack) - F["attack_bias_named"]
F["screen_low_confidence"] = sum(1 for d in ds if d.get("confidence") == "low")
r1 = J("screening/round-1/screening-summary.json")
F["round_one_screened"], F["round_one_included"], F["round_one_threat_signal"] = r1["screened"], r1["included"], r1["threat_signal"]
k1, k2 = J("screening/round-1/kappa.json"), J("screening/kappa.json")
F["kappa_round_one"], F["agree_round_one"] = "%.2f" % k1["cohens_kappa"], "%.0f" % (100 * k1["raw_agreement"])
F["kappa_round_two"], F["agree_round_two"] = "%.2f" % k2["cohens_kappa"], "%.0f" % (100 * k2["raw_agreement"])
F["kappa_sample"] = k2["n_scored"]

# first-round disagreement pattern (the reason for amendment 2)
r1key = J("screening/round-1/sample-key.json")["decisions"]
r1hum = J("screening/round-1/screen-answers.json")["answers"]
r1inc = {d["paper_id"]: d for d in J("screening/round-1/screening-includes.json")}
plain = [p for p, a in r1key.items() if a == "include" and not r1inc[int(p)]["threat_signal"]]
threat = [p for p, a in r1key.items() if a == "include" and r1inc[int(p)]["threat_signal"]]
F["round_one_bias_only"] = len(plain)
F["round_one_bias_only_human_excluded"] = sum(1 for p in plain if r1hum[p] == "exclude")
F["round_one_threat_linked"] = len(threat)
F["round_one_threat_linked_agreed"] = sum(1 for p in threat if r1hum[p] == "include")
F["round_one_human_only_includes"] = sum(1 for p, a in r1key.items() if a == "exclude" and r1hum[p] == "include")
F["attack_bias_named_pct"] = "%.0f" % (100.0 * F["attack_bias_named"] / (F["attack_bias_named"] + F["attack_no_bias"]))

# term lists of the two queries, read from the search script itself
import ast
tree = ast.parse(open(ROOT / "scripts" / "10-search.py").read())
for node in tree.body:
    if isinstance(node, ast.Assign) and isinstance(node.value, ast.List) and node.targets[0].id in ("BIAS", "LLM", "ATTACK", "PSY"):
        F["terms_%s" % node.targets[0].id.lower()] = len(node.value.elts)
# the two discarded runs under the frozen protocol; recorded in protocol/amendment-01.md, the run files were not kept
F["discarded_run_matched_arxiv"], F["discarded_run_matched_openalex"], F["discarded_run_returned"] = 754171, 500329, 200
F["pilot_papers"] = len(J("coding/pilot/pilot-papers.json")["papers"])

# ---------- full text
ss = J("fulltext/sample-summary.json")
codes = [r for r in J("coding/codes-all.json") if not r["duplicate_of"]]
main = [r for r in codes if r["stratum"] != "miss_rate_sample"]
miss = [r for r in codes if r["stratum"] == "miss_rate_sample"]
snow_ids = set(json.load(open(C / "fulltext" / "extra-ids.json"))) if (C / "fulltext" / "extra-ids.json").exists() else set()
F["fulltext_sought"] = len(ss["threat_ids"])
F["fulltext_retrieved"] = sum(1 for r in main if r["paper_id"] not in snow_ids) + sum(1 for r in J("coding/codes-all.json") if r["duplicate_of"])
F["fulltext_not_retrieved"] = F["fulltext_sought"] - F["fulltext_retrieved"]
F["fulltext_duplicates"] = sum(1 for r in J("coding/codes-all.json") if r["duplicate_of"])
E_ = [r for r in main if r["eligible"] == "yes"]
srch = [r for r in main if r["paper_id"] not in snow_ids]
F["fulltext_coded"] = len(srch)
F["fulltext_ineligible"] = sum(1 for r in srch if r["eligible"] != "yes")
F["snow_ineligible"] = sum(1 for r in main if r["paper_id"] in snow_ids and r["eligible"] != "yes")
F["snow_not_retrieved"] = len(snow_ids) - sum(1 for r in main if r["paper_id"] in snow_ids)
F["amendment_excluded"] = sum(1 for r in main if r.get("eligible_as_coded") == "yes" and r["eligible"] == "no")
F["map_papers"] = len(E_)
F["map_from_snowball"] = sum(1 for r in E_ if r["paper_id"] in snow_ids)
F["map_bias_named"] = sum(1 for r in E_ if r["bias"] != "none_named")
F["map_none_named"] = F["map_papers"] - F["map_bias_named"]
F["miss_sample_drawn"], F["miss_sample_read"] = ss["miss_rate_sample"], len(miss)
F["miss_sample_eligible"] = sum(1 for r in miss if r["eligible"] == "yes")
F["miss_sample_bias_found"] = sum(1 for r in miss if r["eligible"] == "yes" and r["bias"] != "none_named")
qc = collections.Counter(v.split()[0] for r in codes if r["eligible"] == "yes" for v in (r.get("quote_check") or {}).values() if v)
F["quotes_checked"], F["quotes_exact"], F["quotes_fuzzy"] = sum(qc.values()), qc["exact"], qc["fuzzy"]
F["quotes_failed"] = qc.get("FAILED", 0)

B = [r for r in E_ if r["bias"] != "none_named"]          # the papers the research questions are about
def pct(a, b): return "%.0f" % (100.0 * a / b) if b else "0"
def tally(prefix, rows, key):
    for k, n in collections.Counter(r[key] for r in rows).items():
        F["%s_%s" % (prefix, k)] = n
tally("bias", E_, "bias"); tally("threat", B, "threat"); tally("evidence", B, "evidence")
tally("adversary", B, "adversary"); tally("position", B, "attack_position"); tally("mitigation", B, "mitigation")
tally("adveval", B, "adversarial_eval"); tally("extdef", B, "external_defence")
F["rq_papers"] = len(B)
F["mitigation_any"] = sum(1 for r in B if r["mitigation"] != "none")
F["mitigation_none_pct"] = pct(F.get("mitigation_none", 0), len(B))
F["mitigation_tested_under_attack"] = F.get("adveval_yes", 0)
F["defended_pct"] = pct(F.get("evidence_exploit_against_defended_system", 0), len(B))
F["external_defence_among_defended"] = sum(1 for r in B if r["evidence"] == "exploit_against_defended_system" and r["external_defence"] == "yes")
F["pressure_only_pct"] = pct(F.get("adversary_pressure_only", 0), len(B))
F["low_confidence_codes"] = sum(1 for r in E_ if r.get("confidence") == "low")
F["future_work_stated"] = sum(1 for r in B if r.get("future_work"))
# ponytail: keyword counts over the coders' one-line future-work summaries, not a coded field
fw = lambda pat: sum(1 for r in B if re.search(pat, str(r.get("future_work") or ""), re.I))
F["future_multi_turn"] = fw(r"multi-turn|longer (dialogue|conversation|chain)|dialogue history|interactive")
F["future_defence"] = fw(r"defen[cs]e|mitigat|safeguard|guardrail|debias|intervention|adversarial training")
F["future_breadth"] = fw(r"more (llm|model)|other model|model famil|broader range of model|language|multimodal|multilingual|vlm|frontier")

# ---------- abstract-level stratum
at = J("abstract-threat/abstract-threat.json")
F["abstract_stratum"] = len(at)
for k, n in collections.Counter(r["threat"] for r in at).items():
    F["abs_threat_%s" % k] = n

# ---------- snowballing (when run)
sp = C / "snowball" / "snowball-summary.json"
if sp.exists():
    s = json.load(open(sp))
    F["snow_seeds"], F["snow_seeds_resolved"] = s["seeds"], s["seeds_resolved"]
    F["snow_candidates"], F["snow_new"] = s["candidates_distinct"], s["new_candidates_inserted"]
    kn = [r for r in kept if snow(r)]
    F["snow_in_scope"] = len(kn)
    F["snow_published"] = sum(1 for r in kn if status[r["id"]]["status"] == "published")
    dn = [d for p, d in dec.items() if p in {r["id"] for r in kn}]
    F["snow_screened"] = len(dn)
    F["snow_included"] = sum(1 for d in dn if d["decision"] == "include")
    F["snow_attack_bias_named"] = sum(1 for d in dn if d["decision"] == "include" and d["security_kind"] == "attack_on_llm" and d["bias_named"])
    F["snow_coded"] = sum(1 for r in main if r["paper_id"] in snow_ids)
kp = C / "coding" / "coding-kappa.json"
if kp.exists():
    k = json.load(open(kp))
    for f in ("eligible", "bias", "threat", "evidence"):
        if k.get(f):
            F["kappa_code_%s" % f] = "%.2f" % k[f]["cohens_kappa"]
            F["agree_code_%s" % f] = "%d" % round(k[f]["raw_agreement"] * k[f]["n"])
            F["kappa_code_n_%s" % f] = k[f]["n"]
    F["kappa_code_sample"] = k["scored"]
    gone = {"model_manipulates_user", "deceptive_or_evaluation_gaming_behaviour"}   # withdrawn by amendment 04 after the rating
    F["kappa_code_threat_withdrawn"] = sum(1 for d in k["disagreements"] if d["field"] == "threat" and gone & {d["human"], d["agent"]})

# ---------- tables
LBL = {"sycophancy": "Sycophancy", "authority_deference": "Authority deference", "conformity_social_proof": "Conformity, social proof",
       "persuasion_multiple_principles": "Persuasion (several principles)", "consistency_commitment": "Consistency, commitment",
       "framing_anchoring": "Framing, anchoring", "llm_judge_biases": "LLM-judge biases", "overconfidence": "Overconfidence",
       "cognitive_load_distraction": "Cognitive load, distraction$^{\\dagger}$", "confirmation_bias": "Confirmation bias$^{\\dagger}$",
       "other_named": "Other named bias", "several_biases": "Several biases", "none_named": "None named",
       "jailbreak_safety_bypass": "Jailbreak", "prompt_injection_agent_hijack": "Injection, hijack",
       "judge_or_decision_manipulation": "Judge manip.", "misinformation_or_harmful_answer_by_pressure": "Pressure",
       "multi_agent_propagation": "Multi-agent", "data_or_memory_leakage": "Leakage", "poisoning_or_backdoor": "Poison.$^{\\dagger}$",
       "adversarial_input_evasion": "Evasion$^{\\dagger}$", "other": "Other",
       "asserted": "Asserted", "demonstrated_exploit": "Demonstrated", "exploit_against_defended_system": "Against a defended system",
       "answering_model": "Answering model", "judge_or_guardrail": "Judge or guardrail", "tool_using_agent": "Tool-using agent", "multi_agent": "Multi-agent",
       "none": "None", "prompt": "Prompt", "finetuning": "Fine-tuning", "decoding_architectural": "Decoding, architecture",
       "multi_agent_process": "Multi-agent process", "detection_only": "Detection only", "system_design": "System design"}
BIAS = ["sycophancy", "authority_deference", "conformity_social_proof", "persuasion_multiple_principles", "consistency_commitment",
        "framing_anchoring", "llm_judge_biases", "overconfidence", "cognitive_load_distraction", "confirmation_bias", "other_named", "several_biases"]
THREAT = ["jailbreak_safety_bypass", "prompt_injection_agent_hijack", "judge_or_decision_manipulation",
          "misinformation_or_harmful_answer_by_pressure", "multi_agent_propagation", "data_or_memory_leakage", "poisoning_or_backdoor",
          "adversarial_input_evasion", "other"]


def cross(rows, rk, ck, rvals, cvals, path, corner):
    m = collections.Counter((r[rk], r[ck]) for r in rows)
    cvals = [c for c in cvals if any(m[(r, c)] for r in rvals)]
    rvals = [r for r in rvals if any(m[(r, c)] for c in cvals)]
    lines = ["\\begin{tabular}{@{}l" + "r" * (len(cvals) + 1) + "@{}}", "\\toprule",
             corner + " & " + " & ".join("\\rotatebox{60}{%s}" % LBL[c] for c in cvals) + " & \\rotatebox{60}{Total} \\\\", "\\midrule"]
    for r in rvals:
        cells = [str(m[(r, c)]) if m[(r, c)] else "\\textperiodcentered" for c in cvals]
        lines.append("%s & %s & %d \\\\" % (LBL[r], " & ".join(cells), sum(m[(r, c)] for c in cvals)))
    lines += ["\\midrule", "Total & " + " & ".join(str(sum(m[(r, c)] for r in rvals)) for c in cvals) + " & %d \\\\" % len(rows),
              "\\bottomrule", "\\end{tabular}"]
    open(ROOT / "paper" / "tables" / path, "w").write("\n".join(lines) + "\n")
    empty = sum(1 for r in rvals for c in cvals if not m[(r, c)])
    return len(rvals), len(cvals), empty


nr, nc, empty = cross(B, "bias", "threat", BIAS, THREAT, "bias-threat.tex", "Bias $\\downarrow$ \\quad Threat $\\rightarrow$")
F["matrix_rows"], F["matrix_cols"], F["matrix_cells"], F["matrix_empty"] = nr, nc, nr * nc, empty
F["matrix_empty_pct"] = pct(empty, nr * nc)
cross(B, "threat", "evidence", THREAT, ["asserted", "demonstrated_exploit", "exploit_against_defended_system"], "threat-evidence.tex", "Threat")
cross(B, "threat", "attack_position", THREAT, ["answering_model", "judge_or_guardrail", "tool_using_agent", "multi_agent"], "threat-position.tex", "Threat")
cross(B, "bias", "mitigation", BIAS, ["none", "prompt", "finetuning", "decoding_architectural", "multi_agent_process", "detection_only", "system_design"],
      "bias-mitigation.tex", "Bias")
# top cell and concentration
m = collections.Counter((r["bias"], r["threat"]) for r in B)
(tb, tt), tn = m.most_common(1)[0]
F["top_cell_n"], F["top_cell_pct"] = tn, pct(tn, len(B))
top2 = sum(n for _, n in m.most_common(2))
F["top_two_cells_pct"] = pct(top2, len(B))

json.dump({"facts": F, "top_cell": [tb, tt]}, open(C / "facts.json", "w"), indent=1, sort_keys=True)
DIGIT = dict(zip("0123456789", "Zero One Two Three Four Five Six Seven Eight Nine".split()))
camel = lambda k: "".join(DIGIT.get(c, c) for c in "".join(w.capitalize() for w in re.split(r"[_\W]+", k)))   # no digits in a macro name
with open(ROOT / "paper" / "facts.tex", "w") as fh:
    fh.write("% Generated by scripts/100-facts.py. Do not edit: every number in the paper comes from here.\n")
    for k in sorted(F):
        fh.write("\\newcommand{\\fact%s}{%s}\n" % (camel(k), F[k]))
print("%d facts; map: %d papers, %d naming a bias; matrix %dx%d, %d empty cells" % (len(F), F["map_papers"], F["rq_papers"], nr, nc, empty))
