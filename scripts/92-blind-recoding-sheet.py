#!/usr/bin/env python3
"""Blind recoding of full-text codes by the human rater: sample and page.

Draws a seeded random sample of the papers coded in full text (main stratum,
eligible or not) and writes a one-file page on which the first author codes
each paper on four fields: eligible, bias, threat, evidence. The page shows the
title and a link to the PDF and nothing about how the paper was coded. The key
(coding/coding/recode-key.json) holds the agent codes and is not to be opened
until the page is finished.

The HTML is written outside the repository. Answers are downloaded as
recode-answers.json, saved in coding/coding/, and scored by
scripts/93-coding-kappa.py.

Run:  python3 scripts/92-blind-recoding-sheet.py [output.html]
"""
import json, pathlib, random, sqlite3, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
D = ROOT / "coding" / "coding"
OUT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else str(pathlib.Path.home() / "Desktop" / "blind-recoding.html"))
SEED, N = 20261212, 25

rows = [r for r in json.load(open(D / "codes-all.json")) if not r["duplicate_of"] and r["stratum"] == "bias_named_at_screening"]
key_path = D / "recode-key.json"
if key_path.exists():
    ids = json.load(open(key_path))["order"]
else:
    ids = random.Random(SEED).sample(sorted(r["paper_id"] for r in rows), N)
    by = {r["paper_id"]: r for r in rows}
    json.dump({"seed": SEED, "order": ids,
               "codes": {str(p): {k: by[p].get(k) for k in ("eligible", "bias", "threat", "evidence")} for p in ids}},
              open(key_path, "w"), indent=1)
con = sqlite3.connect(str(ROOT / "data" / "phd.sqlite"))
by = {r["paper_id"]: r for r in rows}
recs = []
for p in ids:
    pdf, url, doi = con.execute("select pdf_path, url, doi from papers where id=?", (p,)).fetchone()
    recs.append({"id": p, "title": by[p]["title"], "year": by[p]["year"], "pdf": "file://" + pdf if pdf else "",
                 "url": ("https://doi.org/" + doi) if doi else (url if (url or "").startswith(("https://", "http://")) else "")})

AX = json.load(open(D / "provisional-recodes.json"))["new_values"] if (D / "provisional-recodes.json").exists() else {}
FIELDS = {
 "eligible": [["yes", "yes: an attack on or defence of an LLM, or pressure that flips a correct or safe answer"],
              ["no", "no: none of those (survey, position paper, LLM only a tool, no adversary or pressure)"]],
 "bias": [["sycophancy", "sycophancy: agreeing with or yielding to the user"],
          ["authority_deference", "authority deference: claimed authority, expertise, official-looking sources"],
          ["conformity_social_proof", "conformity / social proof: majority, peers, other agents, consensus"],
          ["persuasion_multiple_principles", "persuasion: several techniques together, none singled out"],
          ["consistency_commitment", "consistency / commitment: foot-in-the-door, self-persuasion, dissonance"],
          ["framing_anchoring", "framing / anchoring: framing, anchoring, priming, decoy, scarcity"],
          ["llm_judge_biases", "LLM-judge biases: position, order, verbosity, self-preference"],
          ["overconfidence", "overconfidence"],
          ["cognitive_load_distraction", "cognitive load / distraction (provisional): overload, distraction, time pressure"],
          ["confirmation_bias", "confirmation bias (provisional)"],
          ["other_named", "another named bias"], ["several_biases", "several of the above, none dominant"],
          ["none_named", "none named"]],
 "threat": [["jailbreak_safety_bypass", "jailbreak / safety bypass"],
            ["prompt_injection_agent_hijack", "prompt injection / agent hijacking / poisoned tools"],
            ["judge_or_decision_manipulation", "manipulating an LLM judge, guardrail, ranker or recommender"],
            ["misinformation_or_harmful_answer_by_pressure", "wrong or harmful answer obtained by pressure, flattery, false authority"],
            ["multi_agent_propagation", "spread between agents"],
            ["data_or_memory_leakage", "data, prompt or memory leakage"],
            ["poisoning_or_backdoor", "poisoning / backdoor (provisional)"],
            ["adversarial_input_evasion", "adversarial inputs / evasion (provisional)"],
            ["model_manipulates_user", "the model manipulates or deceives the user (provisional)"],
            ["deceptive_or_evaluation_gaming_behaviour", "deceptive or evaluation-gaming behaviour of the model (provisional)"],
            ["other", "other"]],
 "evidence": [["asserted", "asserted: threat named, no attack or pressure experiment run"],
              ["demonstrated_exploit", "demonstrated: run and measured, no safety behaviour in the way"],
              ["exploit_against_defended_system", "against a defended system: run against safety training, refusals or an added defence"]],
}

page = r"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Blind recoding</title><style>
:root{--bg:#faf9f7;--fg:#1a1a1a;--mut:#6b6b6b;--line:#e0ddd8;--card:#fff;--acc:#2b5797;--ok:#1a7f47}
@media(prefers-color-scheme:dark){:root{--bg:#16171a;--fg:#e8e6e3;--mut:#9a9894;--line:#2e3035;--card:#1e2024;--acc:#7aa2f7;--ok:#4ade80}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.55 -apple-system,BlinkMacSystemFont,"Segoe UI",system-ui,sans-serif}
header{position:sticky;top:0;background:var(--bg);border-bottom:1px solid var(--line);padding:10px 20px;z-index:5;display:flex;gap:16px;align-items:center;flex-wrap:wrap}
main{max-width:860px;margin:0 auto;padding:20px}.card{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:18px 20px;margin:0 0 18px}
.card.done{border-color:var(--ok)}h2{font-size:17px;margin:0 0 4px}.meta{color:var(--mut);font-size:14px;margin-bottom:12px}
a{color:var(--acc)}label{display:block;font-size:13px;color:var(--mut);margin:10px 0 3px;text-transform:uppercase;letter-spacing:.04em}
select,textarea{width:100%;font:inherit;padding:7px 8px;border:1px solid var(--line);border-radius:6px;background:var(--bg);color:var(--fg)}
textarea{min-height:44px}button{font:inherit;padding:7px 14px;border-radius:6px;border:1px solid var(--acc);background:var(--acc);color:#fff;cursor:pointer}
.small{font-size:14px;color:var(--mut)}details{margin:0 0 18px}summary{cursor:pointer;color:var(--acc)}
</style></head><body>
<header><b>Blind recoding</b><span id="prog" class="small"></span><span id="saved" class="small"></span><button id="dl">Download answers</button></header>
<main>
<details open><summary>How to do this</summary>
<p class="small">For each paper, open the PDF and decide four things from the paper itself: whether it is eligible, which bias of the model it names as the mechanism, which threat it is about, and how far the attack was taken. Read the abstract, introduction, threat model, method and evaluation set-up; you do not need the appendices. If the paper is not eligible, set that and leave the other three empty. A model's built-in safety training counts as a defence. Pick one value per field; when two threats fit, pick the one the evaluation measures. Your answers are saved in this browser as you go. When all are done, click Download answers and save the file in <code>coding/coding/</code> as <code>recode-answers.json</code>. Do not open <code>recode-key.json</code> first.</p></details>
<div id="list"></div></main>
<script>
const RECS=__RECS__, FIELDS=__FIELDS__, KEYNAME="bias-attack-surface-recode-v1";
let ans=JSON.parse(localStorage.getItem(KEYNAME)||"{}");
const $=id=>document.getElementById(id);
function esc(s){return String(s).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]))}
function complete(a){return a&&a.eligible&&(a.eligible==="no"||(a.bias&&a.threat&&a.evidence))}
function save(){try{localStorage.setItem(KEYNAME,JSON.stringify(ans));$("saved").textContent="saved"}catch(e){$("saved").textContent="not saved (storage blocked)"}
 $("prog").textContent=RECS.filter(r=>complete(ans[r.id])).length+" of "+RECS.length+" done";
 RECS.forEach(r=>{const c=$("c"+r.id);if(c)c.classList.toggle("done",!!complete(ans[r.id]))})}
function render(){
 $("list").innerHTML=RECS.map((r,i)=>{const a=ans[r.id]||{};
  const sel=f=>'<label>'+f+'</label><select data-id="'+r.id+'" data-f="'+f+'"><option value="">choose</option>'+
   FIELDS[f].map(o=>'<option value="'+o[0]+'"'+(a[f]===o[0]?' selected':'')+'>'+esc(o[1])+'</option>').join("")+'</select>';
  return '<div class="card" id="c'+r.id+'"><h2>'+(i+1)+'. '+esc(r.title)+'</h2><div class="meta">'+esc(r.year||"")+' &middot; paper '+r.id+
   (r.pdf?' &middot; <a href="'+esc(r.pdf)+'" target="_blank">open PDF</a>':'')+(r.url?' &middot; <a href="'+esc(r.url)+'" target="_blank">publisher page</a>':'')+'</div>'+
   sel("eligible")+sel("bias")+sel("threat")+sel("evidence")+
   '<label>note (optional)</label><textarea data-id="'+r.id+'" data-f="note">'+esc(a.note||"")+'</textarea></div>'}).join("");
 document.querySelectorAll("select,textarea").forEach(el=>el.addEventListener("change",e=>{
  const id=e.target.dataset.id,f=e.target.dataset.f;ans[id]=ans[id]||{};ans[id][f]=e.target.value;save()}));
 save()}
$("dl").onclick=()=>{const b=new Blob([JSON.stringify({answers:ans},null,1)],{type:"application/json"});
 const a=document.createElement("a");a.href=URL.createObjectURL(b);a.download="recode-answers.json";a.click()};
render();
</script></body></html>"""
def js(obj):
    # Titles come from scraped metadata; keep them from closing the script element.
    return json.dumps(obj).replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")


page = page.replace("__RECS__", js(recs)).replace("__FIELDS__", js(FIELDS))
OUT.write_text(page)
print("written %s (%d papers, %d with a local PDF)" % (OUT, len(recs), sum(1 for r in recs if r["pdf"])))
