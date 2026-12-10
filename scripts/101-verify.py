#!/usr/bin/env python3
"""Recomputes the paper's headline numbers by a second route and compares.

scripts/100-facts.py counts from the JSON files the pipeline writes. This
script counts the same things from the study database, where the phd CLI stored
every screening decision, eligibility decision and facet assignment as it was
ingested. A disagreement means a file and the database have diverged, and the
build should not be trusted until it is explained. Exits non-zero on any
mismatch.

Run:  python3 scripts/101-verify.py
"""
import json, pathlib, sqlite3, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
F = json.load(open(ROOT / "coding" / "facts.json"))["facts"]
con = sqlite3.connect(str(ROOT / "data" / "phd.sqlite"))
q = lambda sql, *a: con.execute(sql, a).fetchone()[0]

codes = json.load(open(ROOT / "coding" / "coding" / "codes-all.json"))
miss = set(json.load(open(ROOT / "coding" / "fulltext" / "sample-summary.json"))["miss_ids"])
main_ids = [r["paper_id"] for r in codes if not r["duplicate_of"] and r["paper_id"] not in miss]
ph = ",".join("?" * len(main_ids))
SNOW = "select id from papers where source='openalex-snowball'"

checks = {
 "records_distinct_search": q("select count(*) from papers where source!='openalex-snowball'"),
 "screened": q("select count(*) from screening_decisions where stage='screening' and decided_by='agent:screener-v3' and paper_id not in (%s)" % SNOW),
 "screen_included": q("select count(*) from screening_decisions where stage='screening' and decided_by='agent:screener-v3' and decision='include' and paper_id not in (%s)" % SNOW),
 "round_one_screened": q("select count(*) from screening_decisions where stage='screening' and decided_by='agent:screener'"),
 "round_one_included": q("select count(*) from screening_decisions where stage='screening' and decided_by='agent:screener' and decision='include'"),
 "map_papers": q("select count(*) from screening_decisions where stage!='screening' and decided_by='agent:coder' and decision='include' and paper_id in (%s)" % ph, *main_ids),
 "fulltext_ineligible": q("select count(*) from screening_decisions where stage!='screening' and decided_by='agent:coder' and decision='exclude' and paper_id in (%s) and paper_id not in (%s)" % (ph, SNOW), *main_ids),
 "rq_papers": q("select count(*) from facet_assignments where axis='bias_v2' and assigned_by='agent:coder' and value!='none_named' and paper_id in (%s)" % ph, *main_ids),
 "bias_sycophancy": q("select count(*) from facet_assignments where axis='bias_v2' and assigned_by='agent:coder' and value='sycophancy' and paper_id in (%s)" % ph, *main_ids),
}
B = "select paper_id from facet_assignments where axis='bias_v2' and assigned_by='agent:coder' and value!='none_named' and paper_id in (%s)" % ph
for fact, axis, value in (("threat_jailbreak_safety_bypass", "threat", "jailbreak_safety_bypass"),
                          ("threat_misinformation_or_harmful_answer_by_pressure", "threat", "misinformation_or_harmful_answer_by_pressure"),
                          ("evidence_exploit_against_defended_system", "evidence", "exploit_against_defended_system"),
                          ("mitigation_none", "mitigation", "none"), ("adveval_yes", "adversarial_eval", "yes"),
                          ("adversary_pressure_only", "adversary", "pressure_only"), ("position_answering_model", "attack_position", "answering_model")):
    checks[fact] = q("select count(*) from facet_assignments where axis=? and value=? and assigned_by='agent:coder' and paper_id in (%s)" % B, axis, value, *main_ids)
checks["top_cell_n"] = q("select max(n) from (select count(*) n from facet_assignments a join facet_assignments b on a.paper_id=b.paper_id "
                         "where a.axis='bias_v2' and b.axis='threat' and a.assigned_by='agent:coder' and b.assigned_by='agent:coder' "
                         "and a.value!='none_named' and a.paper_id in (%s) group by a.value, b.value)" % ph, *main_ids)

# no paper may hold two values on one axis, and every stored value must equal the coded one
dbv = {}
for pid, axis, val in con.execute("select paper_id, axis, value from facet_assignments where assigned_by='agent:coder'"):
    dbv.setdefault((pid, axis), []).append(val)
byid = {r["paper_id"]: r for r in codes if r["eligible"] == "yes" and not r["duplicate_of"]}
stale = sum(1 for (pid, axis), vals in dbv.items()
            if pid in byid and (len(vals) > 1 or vals[0] != byid[pid]["bias" if axis == "bias_v2" else axis]))
checks["__stale_or_doubled_assignments"] = stale
F["__stale_or_doubled_assignments"] = 0

bad = 0
for k, v in checks.items():
    ok = str(F.get(k)) == str(v)
    bad += not ok
    print("%-55s facts=%-6s database=%-6s %s" % (k, F.get(k), v, "ok" if ok else "MISMATCH"))
print("%d checks, %d mismatches" % (len(checks), bad))
sys.exit(1 if bad else 0)
