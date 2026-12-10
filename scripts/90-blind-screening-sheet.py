#!/usr/bin/env python3
"""Blind second screening: draws the sample and writes a one-file screening page.

An agent cannot be its own second rater, so the human first author screens a
sample blind. The page carries title, venue, year and abstract and nothing about
the first decision. The sample is stratified on the agent's decision (recorded
in coding/screening/sample-key.json, which is not to be opened until the page is
finished). Seed committed here before the draw.

The HTML is written outside the repository; this generator is the committed
instrument. Answers are downloaded as screen-answers.json and saved in
coding/screening/, then scripts/91-kappa.py computes agreement.

Run:  python3 scripts/90-blind-screening-sheet.py [output.html]
"""
import glob, json, os, pathlib, random, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
S = ROOT / "coding" / "screening"
OUT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else str(pathlib.Path.home() / "Desktop" / "blind-screening-round-2.html"))
SEED, N = 20261211, 50   # round 2; round 1 used 20261210

recs = {}
for f in glob.glob(str(S / "batches" / "screen-*.json")):
    for r in json.load(open(f))["records"]:
        recs[r["paper_id"]] = r
decided = {}
for f in glob.glob(str(S / "decisions" / "screen-*.json")):
    for d in json.load(open(f))["decisions"]:
        decided[d["paper_id"]] = d["decision"]

key_path = S / "sample-key.json"
if key_path.exists():
    ids = [int(k) for k in json.load(open(key_path))["order"]]
else:
    inc = sorted(p for p, d in decided.items() if d == "include")
    exc = sorted(p for p, d in decided.items() if d == "exclude")
    rng = random.Random(SEED)
    n_inc = round(N * len(inc) / len(decided))
    ids = rng.sample(inc, n_inc) + rng.sample(exc, N - n_inc)
    rng.shuffle(ids)
    json.dump({"seed": SEED, "order": ids, "decisions": {str(p): decided[p] for p in ids}}, open(key_path, "w"), indent=1)

records = [{"id": i, "title": recs[i]["title"] or "", "venue": recs[i]["venue"] or "", "year": recs[i]["year"],
            "abstract": (recs[i]["abstract"] or "").strip()} for i in ids]

CRITERIA = """
<b>One question: does this paper have a security angle on an LLM or LLM-based system?</b>
<br><br>
<b>Include</b> if it is about any of: an <b>attack</b> on an LLM system, a weakness an adversary can exploit, or a
<b>defence</b> (jailbreaks, prompt injection, adversarial inputs, backdoors, poisoning, extraction, privacy attacks,
manipulating a model, agent or LLM judge, guardrails, red-teaming); <b>misuse</b> of an LLM by an adversary
(phishing, malware, scams, disinformation); or an <b>LLM used for a security task</b> (detecting attacks, malware,
vulnerable code, phishing, fake news).
A paper that pressures a model into giving up a correct or safe answer (pushback, false authority, persuasion)
and treats that as a risk counts, even without the word attack.
<b>A named cognitive bias is not required.</b>
<br><br>
<b>Exclude</b> if: it is a survey, review or other secondary study; it is not a full paper (abstract, poster,
editorial, short commentary); no LLM is an object of study (humans, classical ML, AI in general);
or there is <b>no security angle</b> &mdash; a bias benchmark, a calibration method, a study of reasoning,
fairness or accuracy with no adversary, exploit, misuse or defence in view. &ldquo;Vulnerable&rdquo; or
&ldquo;robust&rdquo; alone is not a security angle.
<br><br>
Uncertain &rarr; include. Publication status is already decided; do not judge it.
"""

page = """<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Blind second screening</title><style>
:root{--bg:#faf9f7;--fg:#1a1a1a;--mut:#6b6b6b;--line:#e0ddd8;--card:#fff;--inc:#1a7f47;--exc:#b3341f;--acc:#2b5797}
@media(prefers-color-scheme:dark){:root{--bg:#16171a;--fg:#e8e6e3;--mut:#9a9894;--line:#2e3035;--card:#1e2024;--inc:#4ade80;--exc:#f87171;--acc:#7aa2f7}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);
font:16px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI",system-ui,sans-serif}
header{position:sticky;top:0;background:var(--bg);border-bottom:1px solid var(--line);padding:10px 20px;z-index:5}
.bar{height:4px;background:var(--line);border-radius:2px;overflow:hidden;margin-top:8px}
.bar>div{height:100%;background:var(--acc);width:0;transition:width .2s}
.row{display:flex;align-items:center;gap:14px;flex-wrap:wrap}
.count{font-variant-numeric:tabular-nums;color:var(--mut);font-size:14px}
main{max-width:820px;margin:0 auto;padding:26px 20px 140px}
.card{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:24px}
h1{font-size:21px;line-height:1.35;margin:0 0 6px}
.meta{color:var(--mut);font-size:13px;margin-bottom:18px}
.abs{white-space:pre-wrap}
.none{color:var(--mut);font-style:italic}
footer{position:fixed;bottom:0;left:0;right:0;background:var(--bg);border-top:1px solid var(--line);padding:14px 20px}
.acts{max-width:820px;margin:0 auto;display:flex;gap:12px;align-items:center;flex-wrap:wrap}
button{font:inherit;font-weight:600;padding:11px 20px;border-radius:8px;border:1px solid var(--line);
background:var(--card);color:var(--fg);cursor:pointer}
button:hover{border-color:var(--acc)}
#inc{border-color:var(--inc);color:var(--inc)}#exc{border-color:var(--exc);color:var(--exc)}
.k{display:inline-block;border:1px solid var(--line);border-radius:4px;padding:0 5px;font-size:12px;color:var(--mut)}
.small{font-size:13px;color:var(--mut)}
details{margin-top:16px}summary{cursor:pointer;color:var(--acc);font-size:14px}
.crit{font-size:13.5px;line-height:1.7;color:var(--mut);border-left:2px solid var(--line);padding-left:14px;margin-top:10px}
.done{text-align:center;padding:60px 20px}
.tag{font-size:12px;padding:2px 8px;border-radius:99px;border:1px solid var(--line);color:var(--mut)}
</style></head><body>
<header><div class="row">
<strong>Blind second screening</strong>
<span class="count" id="count"></span>
<span class="tag" id="saved">saved locally</span>
</div><div class="bar"><div id="prog"></div></div></header>
<main id="main"></main>
<footer><div class="acts">
<button id="inc">Include <span class="k">I</span></button>
<button id="exc">Exclude <span class="k">E</span></button>
<button id="back">Back <span class="k">&larr;</span></button>
<span class="small" id="hint"></span>
<span style="flex:1"></span>
<button id="dl">Download answers</button>
</div></footer>
<noscript><p style="padding:20px">This page needs JavaScript.</p></noscript>
<script>
// A blank page is the worst possible failure for a one-shot instrument: it looks
// identical to "no records". Any error is shown instead.
addEventListener("error",e=>{document.body.insertAdjacentHTML("afterbegin",
 '<pre style="background:#b3341f;color:#fff;padding:14px;margin:0;white-space:pre-wrap">'+
 'Script error: '+(e.message||e)+'</pre>')});
const RECORDS=__RECORDS__, CRITERIA=__CRITERIA__, KEYNAME="bias-attack-surface-screen-v2";
let answers=JSON.parse(localStorage.getItem(KEYNAME)||"{}");
let i=RECORDS.findIndex(r=>!(r.id in answers)); if(i<0)i=RECORDS.length;
const $=id=>document.getElementById(id);
function save(){try{localStorage.setItem(KEYNAME,JSON.stringify(answers))}catch(e){$("saved").textContent="not saved (storage blocked)"}}
function esc(s){const d=document.createElement("div");d.textContent=s;return d.innerHTML}
function render(){
 const n=RECORDS.length, done=Object.keys(answers).length;
 $("count").textContent=done+" of "+n+" decided";
 $("prog").style.width=(100*done/n)+"%";
 if(i>=n){
  $("main").innerHTML='<div class="done"><h1>All '+n+' decided.</h1>'+
   '<p class="small">Download the answers and save them in coding/screening/ as '+
   '<code>screen-answers.json</code>, then run <code>python3 scripts/91-kappa.py</code>.</p></div>';
  $("hint").textContent=""; return;
 }
 const r=RECORDS[i];
 $("main").innerHTML='<div class="card"><h1>'+esc(r.title)+'</h1>'+
  '<div class="meta">'+esc(r.venue||"venue not recorded")+' &middot; '+(r.year||"year unknown")+
  ' &middot; id '+r.id+'</div>'+
  (r.abstract?'<div class="abs">'+esc(r.abstract)+'</div>'
             :'<div class="none">No abstract &mdash; decide on the title alone.</div>')+
  '<details><summary>Criteria</summary><div class="crit">'+CRITERIA+'</div></details></div>';
 $("hint").textContent=(r.id in answers)?("previously: "+answers[r.id]):"";
 window.scrollTo(0,0);
}
function decide(v){ if(i>=RECORDS.length)return; answers[RECORDS[i].id]=v; save(); i++; render(); }
$("inc").onclick=()=>decide("include"); $("exc").onclick=()=>decide("exclude");
$("back").onclick=()=>{ if(i>0){i--;render();} };
$("dl").onclick=()=>{
 const blob=new Blob([JSON.stringify({answers:answers},null,1)],{type:"application/json"});
 const a=document.createElement("a");a.href=URL.createObjectURL(blob);a.download="screen-answers.json";a.click();
};
addEventListener("keydown",e=>{
 if(e.metaKey||e.ctrlKey)return;
 const k=e.key.toLowerCase();
 if(k==="i"){decide("include")} else if(k==="e"){decide("exclude")}
 else if(e.key==="ArrowLeft"){ if(i>0){i--;render();} }
 else if(e.key==="ArrowRight"){ if(i<RECORDS.length){i++;render();} }
});
try{render()}catch(err){document.body.insertAdjacentHTML("afterbegin",
 '<pre style="background:#b3341f;color:#fff;padding:14px;white-space:pre-wrap">'+
 'Render failed: '+err.message+'</pre>')}
</script></body></html>"""

# json.dumps for both: CRITERIA is multi-line HTML, and splicing it raw into a
# single-quoted JS literal broke the string and rendered a blank page.
def js(obj):
    # Titles and abstracts come from scraped metadata; keep them from closing the script element.
    return json.dumps(obj).replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")


page = (page.replace("__RECORDS__", js(records))
            .replace("__CRITERIA__", json.dumps(" ".join(CRITERIA.split()))))
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(page)
print("written %s (%d records)" % (OUT, len(records)))
