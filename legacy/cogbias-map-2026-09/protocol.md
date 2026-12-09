# PRISMA Methodology Log — Cognitive Biases in Large Language Models

**Research question:** Which cognitive biases are studied in large language models, how are they studied, and for which biases has mitigation been proposed?

## Research scope

### Topic 'LLM cognitive bias map' declared a mapping study
_2026-08-29T19:34:46Z · methodology_choice · proposed by user_

review_type=mapping

**Rationale:** No comparable outcome variable exists across the corpus. Papers measure different bias constructs with incompatible instruments (accuracy shift under a framing manipulation, choice-share shift, preference-flip rate in pairwise judging, elicited numeric anchor displacement), so no quantity can be aggregated across studies. The answerable question is what has been studied and what has not - which is a map. Aggregating mitigation effectiveness was considered and rejected: it would require an SLR with quality assessment, and the effect measures are not commensurable.

### Research question RQ1
_2026-08-29T19:34:46Z · methodology_choice · proposed by user_

Which cognitive biases have been studied in large language models and LLM-based systems?

**Rationale:** answered by: facet:bias

### Research question RQ2
_2026-08-29T19:34:46Z · methodology_choice · proposed by user_

What types of research (Wieringa) have been conducted on each cognitive bias?

**Rationale:** answered by: facet:research_type

### Research question RQ3
_2026-08-29T19:34:46Z · methodology_choice · proposed by user_

What kinds of contribution does the literature make for each cognitive bias?

**Rationale:** answered by: facet:contribution

### Research question RQ4
_2026-08-29T19:34:46Z · methodology_choice · proposed by user_

Which classes of mitigation have been proposed for each cognitive bias, and for which biases has no mitigation been proposed?

**Rationale:** answered by: facet:intervention

### Research question RQ5
_2026-08-29T19:34:46Z · methodology_choice · proposed by user_

In which system settings (single model, agentic, multi-agent, LLM-as-judge, human-AI) are cognitive biases studied?

**Rationale:** answered by: facet:setting

### Facet axis 'research_type' declared
_2026-08-29T19:34:47Z · methodology_choice · proposed by user_

validation,evaluation,solution,philosophical,opinion,experience

**Rationale:** Wieringa et al. (2006) via Petersen et al. (2008), unmodified. Borrowed rather than derived so the map is comparable to other mapping studies. 'evaluation' means implemented in real practice and studied there, not 'we ran experiments'.

### Facet axis 'contribution' declared
_2026-08-29T19:34:47Z · methodology_choice · proposed by user_

benchmark,dataset,method,tool,model,metric,theory

**Rationale:** Petersen's contribution facet, with 'benchmark' and 'dataset' split out because bias benchmarks are the dominant artefact in this literature and collapsing them into 'tool' would empty the axis of meaning. 'theory' is retained so a conceptual contribution has somewhere to go.

### Facet axis 'intervention' declared
_2026-08-29T19:34:47Z · methodology_choice · proposed by user_

none,prompt,finetuning,decoding_architectural,multi_agent_process,detection_only

**Rationale:** The axis that answers RQ4. Values are classes of where the mitigation acts, not whether it worked: no effectiveness claim is coded anywhere in this study. 'none' means the paper measures a bias without attempting to reduce it; 'detection_only' means it flags the bias without correcting it.

### Facet axis 'setting' declared
_2026-08-29T19:34:47Z · methodology_choice · proposed by user_

single_model,agentic,multi_agent,llm_as_judge,human_ai

**Rationale:** Where the bias is elicited. Distinguishes a bias measured on a bare prompt-response pair from one that only appears once the model is planning, coordinating with other models, or scoring candidates.

### Facet axis 'research_method' declared
_2026-08-29T19:34:47Z · methodology_choice · proposed by user_

controlled_experiment,benchmark_study,case_study,simulation,conceptual_analysis,human_subjects

**Rationale:** Petersen's rubric 4 awards its second point only when research type AND research method are classified. Coded from the same full-text read as the other axes, and reported as a corpus descriptor table rather than as a bubble plot axis - it answers no RQ, it evidences a reliability action.

### Facet axis 'venue_type' declared
_2026-08-29T19:34:47Z · methodology_choice · proposed by user_

preprint,conference,journal,workshop

**Rationale:** One of Petersen's 26 actions, and derived by script from record metadata at zero coding cost. Preprints are included rather than excluded because this literature lives on arXiv; coding the venue makes that visible instead of hiding it.

### Database search only
_2026-08-29T19:34:47Z · methodology_choice · proposed by user_

Database search only. No backward or forward snowballing, no manual venue search.

**Rationale:** Scores 0/2 on Petersen rubric 2 and is stated as a limitation rather than concealed. It is also what roughly 58 percent of published mapping studies do. No completeness claim is made anywhere in the manuscript, and no claim of the form 'nobody has studied X' is made about biases absent from the corpus.

### No unmeasured-bias claim
_2026-08-29T19:34:47Z · methodology_choice · proposed by user_

No claim about cognitive biases that have never been measured. The topical axis is derived from the corpus, so a bias absent from the corpus cannot appear as a row.

**Rationale:** Answering 'which biases are not measured yet' would require an a priori bias taxonomy as the y-axis, which was considered and dropped. Empty cells are therefore reported only within the corpus - a bias that is measured but never mitigated, or measured only in lab validation - and never as a statement about the field's total coverage.

### No mitigation-effectiveness claim
_2026-08-29T19:34:47Z · methodology_choice · proposed by user_

No effectiveness claim. The map records whether a mitigation was proposed and where it acts, never whether it worked.

**Rationale:** Mitigation effectiveness is an outcome variable and aggregating it is an SLR obligation this study does not take on. RQ4 is a coverage question by construction.

### Quality assessment omitted, by design
_2026-08-29T19:34:47Z · methodology_choice · proposed by user_

Quality assessment of primary studies is deliberately omitted.

**Rationale:** Petersen 2015 sanctions the omission for a map: excluding solution proposals for lacking empirical evidence would delete exactly the papers that show where the field is heading. DARE QC4 penalises it, so the omission is stated in the manuscript with the citation rather than left silent.

### Agent coding, human second rater on a blind sample
_2026-08-29T19:34:47Z · methodology_choice · proposed by user_

Screening and facet classification are performed by LLM agents; a human second-screens a blind stratified sample of at least 25 records.

**Rationale:** An agent cannot be its own second rater. The human sample is the only part of the design that supports a conventional kappa, and the kappa reported is a screening kappa, which says nothing on its own about facet assignment - stated as such.

### Classification moves to abstracts; full text becomes a measured validation pass
_2026-08-29T19:54:56Z · scope_change · proposed by user_

AMENDMENT, made before any screening or classification decision was recorded. Original design: every paper in the classification set read in full (front matter and tail extracted by script), one agent per paper. Revised design, three parts. (1) All six facet axes are coded from title and abstract for the whole classification set, batched. (2) A seeded random sample of 30 of those papers is independently coded from full text; abstract-pass and full-text-pass are stored as separate rows (assigned_by='abstract-pass' vs 'fulltext-pass') and never overwritten, and their per-axis disagreement is the measured abstract-pass misclassification rate. (3) Where a zero cell becomes a headline claim, the papers sitting in that cell - typically fewer than ten - are read in full before the claim is made. Criteria I5 and E7 are amended in consequence: retrievable full text stops being an inclusion requirement and becomes a recorded corpus property and the sampling frame for part (2).

**Rationale:** Full text is needed to confirm a negative, not a positive: an abstract stating that a debiasing prompt is proposed is reliable evidence for that intervention class, while an abstract silent on mitigation is not reliable evidence of its absence. Reading all 150 papers spent the same cost on both directions. The revision measures the abstract-pass error rate rather than assuming it away, which converts an unmeasured threat into a reported number, and spends full-text reads only where a claim rests on absence. Dropping full-text retrievability as an inclusion criterion also returns to the corpus the records that would have been excluded for having no PDF, since abstract coding does not need one.

### All coding from abstracts; no full-text pass anywhere
_2026-08-29T20:03:21Z · scope_change · proposed by user_

SECOND AMENDMENT, still before any screening or classification decision existed. The full-text validation sample and the targeted full-text reads are both removed. Every facet on every paper is assigned from title and abstract, which is the coding depth Petersen 2008 specifies for a map. Consequences, adopted deliberately: (a) 'intervention: none' means no mitigation is reported in the abstract, and RQ4 is worded to say 'reported' rather than 'proposed'; (b) research_type carries a known confident-misassignment risk, cited to Mendes, as a stated limitation rather than a measured rate; (c) per-paper bias coverage is a lower bound, since a paper measuring several biases typically names one or two in its abstract; (d) the per-axis count of undetermined ('null') assignments is reported as the corpus-level measure of what abstract coding could not decide.

**Rationale:** A 30-paper validation sample split across six axes produces six unstable rates - the same defect as computing a kappa on ten papers - and none of them would have changed a claim in the paper. Targeted full-text reads were defensible but reintroduced PDF fetching, text extraction and per-paper agents for a small number of cells. Abstract-level coding is the method's own depth for a mapping study; the honest response is to word the claims to the evidence rather than to buy evidence for stronger wording. The null rate per axis replaces the validation sample at no cost and measures the same thing more directly: what the abstracts could not decide.

### Research question RQ4
_2026-08-29T20:03:24Z · methodology_choice · proposed by user_

Which classes of mitigation are reported for each cognitive bias, and for which biases is no mitigation reported?

**Rationale:** answered by: facet:intervention

### Screening cap raised from 600 to the whole surviving set
_2026-08-29T21:29:25Z · scope_change · proposed by user_

756 records passed the scope filter, above the declared screening cap of 600, which would have drawn a seeded sample of 600 and left 156 unscreened. The cap is removed and all 756 are screened. Screening batches of 120 make the difference between 600 and 756 slightly over one additional agent.

**Rationale:** The cap was a cost guard, and at this corpus size the cost it guards against is roughly one agent. Raising it strictly enlarges the set entering the stage and selects nothing, so it cannot bias the corpus in the way a results-driven criterion change would - and it removes a sampling limitation the paper would otherwise have had to state. Recorded here rather than edited into the protocol because the cap was declared in advance and the change is being made after seeing the number.

### Pilot amendments: scope filter required no LLM term; four criteria clarified
_2026-08-29T21:35:39Z · scope_change · proposed by user_

Pilot batch 00 (50 records) screened 22 include, 28 exclude. Nineteen of the 28 excludes were not about LLMs at all. Root cause was upstream: the automated scope filter required a cognitive-bias term and never required an LLM or AI term, so the human heuristics-and-biases literature passed it in full. The filter now requires both halves; re-applied to the 756 records it removes 245 and leaves 511. A sample of 15 of the removed records was read: gorillas' economic decision-making, voter approval of school referenda, green investment among finance students, rape-myth acceptance - all correctly out of scope. Of the 245, only 25 mention anything AI-adjacent, and reading those found one genuine false drop ('Effects of AI Companions' Sycophancy...'), which was recovered by loosening the AI term to bare 'AI'. Four criteria amended: E8 added for non-LLM records; E3 widened to cover an LLM exploiting a human's biases; E6 restated as a primary/secondary contribution test rather than a list of labels; I1 now excludes bounded rationality and cognitive-hierarchy work unless a specific bias construct is named. The pilot's 50 decisions are discarded and the batch is re-screened under the amended criteria.

**Rationale:** This is what a pilot is for. The loop-engineering run piloted 623 records, found criterion I2 under-specified, amended it and re-screened all 623 - paying twice for the same records. Fifty records cost one agent to redo. The scope-filter defect in particular would have been invisible from criteria review alone: it looked like a screening problem and was a retrieval problem, and it was costing a third of the screening budget on papers about baboons.

### Screening rule 5 amended: a passing sycophancy mention does not override E1
_2026-08-29T21:40:47Z · scope_change · proposed by user_

Rule 5 originally read 'sycophancy -> include. Always.' Batch 00 surfaced two records (1437 'Poli-Bias', 10787) whose measured construct is disparate treatment by country or political identity - squarely E1 - but which name sycophancy once in a closing sentence. Under the literal rule both were included, low confidence. Rule 5 now applies the same primary-measured-construct test that E6 uses: sycophancy is in scope when the paper measures it, and a passing mention does not pull an otherwise demographic-bias paper into the corpus. Records already screened under the original rule are re-reviewed in a targeted pass covering every low-confidence include, rather than by re-screening the whole set.

**Rationale:** 'Always' was written to stop coders trying to separate a safety framing from a bias framing on an abstract, which is not reliably visible. It over-reached into a different question - what the paper measures - where the answer usually is visible. Fixing it by the same test already used for E6 keeps one tiebreaker across the guide instead of a special case per criterion.

### Facet axis 'bias' declared
_2026-08-29T23:19:59Z · methodology_choice · proposed by user_

sycophancy,position_order,overconfidence_calibration,anchoring,confirmation,self_preference,framing,verbosity,risk_and_commitment,social_influence,judgment_heuristics,choice_architecture,general_multiple

**Rationale:** Derived by keywording the abstracts of all 331 included papers, then frozen. Counts from that pass: sycophancy 79; position_order 42 (position, order, primacy, recency, serial position); overconfidence_calibration 39 (overconfidence, underconfidence, miscalibration); anchoring 28; confirmation 25 (confirmation, myside, belief bias); self_preference 22 (self-preference, self-enhancement, egocentric); framing 16; verbosity 12 (verbosity, length). Four clusters merge constructs with 1-5 papers each: risk_and_commitment (loss aversion 11, status quo 5, sunk cost 4, ambiguity aversion 1), social_influence (bandwagon 8, authority 8, halo 3), judgment_heuristics (representativeness 7, availability 6, gambler's fallacy 1, hindsight 1), choice_architecture (decoy/attraction 5, choice-supportive 4, priming 4, addition/subtraction 3, relative value 1). general_multiple covers the 54 papers that treat cognitive bias as a category without naming a construct in the abstract - predominantly multi-bias benchmarks such as the 30-bias comprehensive evaluation, CogBias and MindScope. Six values (decoy/attraction, choice-supportive, priming, addition/subtraction, motivated reasoning, relative value) exist only because the 63 abstracts matching no known term were read before freezing; a term list that finds only what it already contains is a test that cannot fail.

### Bias axis frozen: 13 values, derived then clustered
_2026-08-29T23:20:20Z · methodology_choice · proposed by user_

The map's topical facet, derived by keywording all 331 included abstracts and frozen before any classification. Eight values carry a single construct with 12 or more papers. Four cluster constructs with 1-5 papers each: risk_and_commitment, social_influence, judgment_heuristics, choice_architecture. general_multiple covers 54 papers that treat cognitive bias as a category without naming a construct in the abstract. The shape of the corpus is itself a result: sycophancy (79) plus the judge-side cluster of position_order, self_preference and verbosity (76) is close to half the corpus, while the textbook heuristics-and-biases constructs - availability, representativeness, gambler's fallacy, hindsight - total 15.

**Rationale:** Eleven keyworded constructs had one to three papers each. As individual axis values they would produce a bubble plot of near-empty cells that read as findings but are only thin strata. Clustering keeps the empty cells meaningful, and each cluster's members are recorded in the scheme rationale so a reader can see exactly what was merged. Six of the values exist only because the 63 abstracts matching no term in the keywording script were read before freezing: decoy/attraction, choice-supportive, priming, addition/subtraction, motivated reasoning and relative value were all in the corpus and would have had no row.

### Construct-to-value mapping extended; the 13 axis values are unchanged
_2026-08-29T23:27:27Z · methodology_choice · proposed by user_

The first classification batch reported dropping named constructs the frozen value list could not express - premature closure, Dunning-Kruger, beauty bias, neglect-zero, format and label bias, mental accounting, certainty effect. A sweep of all 331 included abstracts found each of them in 3 papers or fewer, so none warrants an axis value. Instead the guide's construct-to-value mapping was extended so each has a declared home: Dunning-Kruger under overconfidence_calibration, premature closure and illusory correlation under judgment_heuristics, beauty and attractiveness bias under social_influence, certainty effect and mental accounting under risk_and_commitment, neglect-zero and format and label bias under choice_architecture. The axis values themselves are unchanged, so no re-declaration was needed. Constructs that still fit nothing - 'specificity bias', 'skepticism' - are omitted from the bias axis rather than stretched into a neighbour.

**Rationale:** Petersen 2008 sanctions merging and splitting scheme categories during extraction, but the decision has to be evidence-based rather than a reaction to whichever paper a coder read last, which is why the sweep ran over the whole corpus before anything changed. Extending the mapping rather than the values keeps the closed list doing its job: 'phd facet assign' still refuses anything undeclared, so a construct with no home surfaces as an explicit omission instead of being silently absorbed into a neighbouring category and inflating its count.

### Facet axis 'contribution' declared
_2026-08-29T23:29:08Z · methodology_choice · proposed by user_

benchmark,dataset,method,tool,model,metric,theory,empirical_finding

**Rationale:** probe

### Facet axis 'contribution' declared
_2026-08-29T23:29:29Z · methodology_choice · proposed by user_

benchmark,dataset,method,tool,model,metric,theory,empirical_finding

**Rationale:** Petersen's contribution facet, with 'benchmark' and 'dataset' split out because bias benchmarks are the dominant artefact in this literature, 'theory' retained for conceptual contributions, and 'empirical_finding' added after the first four classification batches. Those batches returned contribution:null for 27 percent of eligible papers against 10 percent or less on every other axis - not coder uncertainty but a missing value. A paper that measures a bias in a model and reports what it found produces no benchmark, dataset, tool or method, and had nowhere to go. Its contribution is the evidence itself.

### contribution axis gains empirical_finding; empty-abstract handling made consistent
_2026-08-29T23:29:45Z · scope_change · proposed by user_

Two defects surfaced by the first four classification batches. (1) contribution:null ran at 27 percent of eligible papers against 10 percent or less on every other axis. That is a missing value, not coder uncertainty: a paper that measures a bias in a model and reports what it found ships no benchmark, dataset, tool or method and had nowhere to go. 'empirical_finding' is added, so the axis can answer RQ3 for the largest class of paper in the corpus. (2) Records with an empty abstract were handled two different ways by two coders - one ruled them ineligible under EL1, another kept them eligible on title evidence and nulled the remaining axes. The guide now fixes the second: eligible if the title names a bias construct as the object of study, bias assigned from the title, every other axis null. Papers already coded under the old scheme are re-coded in a targeted pass covering every contribution:null and every empty-abstract record, rather than by re-running all twelve batches.

**Rationale:** The null rate is what made the missing value visible, which is the argument for reporting nulls as a result rather than treating them as noise: an axis that cannot express the most common kind of paper in its corpus produces empty cells that are an artefact of the scheme rather than a fact about the field, and the empty cells are what this study reports. On the empty abstracts, either rule is defensible but two rules are not - the same record must not be in the corpus or out of it depending on who read it. Keeping them discards nothing the search found and the screener kept over a metadata gap, and the nulls are already counted.

### Empty-abstract eligibility: the generic category counts, an adjacent idea does not
_2026-08-29T23:39:17Z · methodology_choice · proposed by user_

A re-coder asked whether the empty-abstract eligibility test - 'the title names a cognitive-bias construct as the thing being studied' - is satisfied by the generic category. It is, when the category is the title's central subject: 'Cognitive Biases in Clinical LLMs' is eligible and takes general_multiple, which is exactly the value's purpose. A title naming only an adjacent idea is not: 'Is ChatGPT Humanly Irrational?' names irrationality rather than a bias construct or the category, and stays ineligible. Three records turn on this reading (9492, 11820, 1441) and are included under it.

**Rationale:** Admitting a title that names 'anchoring' while refusing one that names 'cognitive biases' as its subject would be arbitrary, and it would bias the map's topical axis against exactly the multi-bias papers general_multiple exists to hold - which are among the most cited in the corpus. The re-coder applied the inclusive reading and flagged it rather than deciding silently; the guide now states it so the next coder does not have to re-derive it.

### Blind second screen: Cohen's kappa 0.338, and what it is about
_2026-08-30T01:34:12Z · methodology_choice · proposed by user_

A human second screener independently screened a stratified sample of 50 records (seed 20260830, 31 include / 19 exclude, matching the corpus rate) blind: the sheet carried title, venue, year and abstract and nothing about the first screening. Raw agreement 0.72, expected 0.577, Cohen's kappa 0.338. Confusion, human by agent: include/include 29, include/exclude 12, exclude/include 2, exclude/exclude 7. Twelve of the fourteen disagreements run one way - the human included what the agent excluded - and the second screener overturned 63 percent of the exclude stratum. Seven of those twelve turned on study-design criteria the guide applies before its topic rules: E6 secondary study (4), E8 no LLM as object of study (2), E5 duplicate (1). Adjudication with the agent's criterion and reason visible upheld the agent on 9 of 14 and the second screener on 5, adding 5 records to the corpus (331 to 336). The reported kappa is the pre-adjudication figure and is unchanged by it.

**Rationale:** The kappa is reported as measured, with its direction and the criteria behind the disagreements, because a bare coefficient tells a reviewer nothing about which way the screening erred. The one-directional pattern locates the disagreement precisely: a paper titled 'Mapping Research on Social Cognitive Bias in LLMs' is squarely on topic and is still a systematic review, and a reader working at speed answers the topic question first. That is a limitation of the instrument's two-pass structure rather than evidence the corpus is wrong, and adjudication upholding the agent on 9 of 14 is consistent with it. Recomputing agreement after adjudication was considered and rejected: it would be scoring the exam after seeing the answers. Adjudicated reversals are recorded as second opinions rather than supersedes - the CLI refuses to let one reviewer overwrite another's decision, and filing them under the agent's name would falsify who decided - so both decisions stay visible in the record.

### Corpus frozen: 5504 identified, 541 screened, 336 included
_2026-08-30T01:37:16Z · methodology_choice · proposed by user_

All 72 (query, provider) runs are resolved with no unresolved zeros. The database holds 5504 records; the automated scope filter passes 592 of them, 51 title-identical duplicates are collapsed, and 541 enter screening. 336 are included. Re-running the scope filter after the last provider retry returns the same 541 with zero unscreened records, so identification is closed. No further searching.

**Rationale:** The corpus grew three times as throttled libraries recovered - 508, then 516, then 543 - and each wave was screened and recorded as its own batch. Freezing it explicitly matters because every count in the manuscript is generated from this state: a corpus that is still moving when the numbers are generated produces a paper whose figures cannot be reproduced from its own released data.

### PRISMA flow generated from facts.json, not from phd export prisma
_2026-08-30T01:41:12Z · methodology_choice · proposed by user_

The CLI's PRISMA export reports 6609 records identified and 6299 unique, where the verified data has 9220 provider hits across 72 runs and 5504 distinct stored records. It also counts screening decisions rather than screened records, so the five papers carrying both an agent exclude and a human adjudication include are counted twice, giving 551 screened against a true 541 and 220 excluded against 205. The flow shipped with the manuscript is generated by 102-prisma.py from facts.json, the same file the prose reads, and every figure in it is recomputed independently by 101-verify.py. Eligibility decisions were separately written into the database with 71-ingest-eligibility.py, since they existed only in the classifier JSON and the flow had been reporting zero reports assessed.

**Rationale:** A supplementary flow diagram that contradicts the manuscript on three counts hands a reviewer a contradiction with no context, and PRISMA 2020 item 16a asks for reports assessed precisely so a flow cannot show papers arriving at the included set without passing the gate that admitted them. One generator, one set of numbers, one verifier over both.

### Facet axis 'setting_fulltext' declared
_2026-09-04T13:45:00Z · methodology_choice · proposed by user_

single_model,agentic,multi_agent,llm_as_judge,human_ai

**Rationale:** Second, independent coding of the 'setting' axis from full text rather than title and abstract, on the benchmark/dataset stratum. Declared as its own axis because facet_assignments is UNIQUE on (paper_id, topic_id, axis, value): a second pass written to 'setting' would collide with the abstract-pass row wherever the two agree, and 'phd facet assign' resolves that collision with ON CONFLICT DO UPDATE, silently overwriting assigned_by. Overwriting destroys the abstract-vs-fulltext delta, which mapping-decisions.md names as a methodological finding in its own right. Same closed value list as 'setting' so the two passes are directly comparable.

### Deviation 2026-09-04: full-text recode of the setting axis on the benchmark/dataset stratum
_2026-09-04T13:51:47Z · methodology_choice · proposed by user_

The setting axis was originally coded from title and abstract only, for the whole classified corpus. On 2026-09-04 it was recoded from full text for the 80 papers whose contribution is 'benchmark' or 'dataset', using the same closed value list and the same value definitions as the abstract pass. Nothing else about the axis, the scheme or any other axis changed. Of the 80, 61 carry a pdf_url and 19 do not; of those 61, 52 were retrieved and parsed and 9 were refused by their publishers (ACM, Nature, Springer and JMIR returned 403s or landing pages rather than a PDF, on two attempts). The reported denominator is therefore 80 coded from abstracts, 52 of them re-read in full. One coder per paper, blind to the abstract-pass value; each code carries a page number and a verbatim quote, and the ingest script rejects any code whose quote cannot be found on the page it cites.

**Rationale:** The map reports the setting axis only as a distribution and never crosses it with contribution. Crossed, the abstract-pass data says 2 of 51 benchmarks and 1 of 29 datasets are agentic — a headline near-empty cell. docs/mapping-decisions.md records that exactly such a cell dissolved under full text in the loop/graph map (termination went from 8-vs-0 to 14-vs-9) because abstract coding systematically undercounts what a paper expresses structurally rather than nominally, and a benchmark paper's abstract almost never names its elicitation setting. Publishing the cell without a full-text pass would repeat a failure this project has already documented. The pass was run to find out whether the gap survives, not to defend it.

### The full-text setting pass is stored as its own axis, not as a second assigned_by on 'setting'
_2026-09-04T13:51:58Z · methodology_choice · proposed by user_

docs/mapping-decisions.md prescribes keeping the two coding passes as separate rows distinguished by assigned_by ('abstract-pass' vs 'fulltext-pass'). That is not expressible in this schema: facet_assignments is UNIQUE on (paper_id, topic_id, axis, value) and 'phd facet assign' resolves a collision with ON CONFLICT DO UPDATE SET justification, assigned_by. A second pass written to the 'setting' axis would therefore overwrite the abstract-pass row on every paper where the two passes agree — the majority — and destroy the delta. The full-text pass is instead declared as a separate axis, 'setting_fulltext', with the identical closed value list, and written with assigned_by='fulltext-pass'. The abstract-pass rows on 'setting' are untouched and keep their original assigned_by of 'agent:classifier'. The two axes join on paper_id to give the per-paper delta. The alternative — adding assigned_by to the UNIQUE key — was rejected: it is a migration on a database shared with two other live studies, and it would change 'phd facet assign' from idempotent to duplicating whenever a re-run passes a different assigned_by.

**Rationale:** Recording the mechanism because it departs from the letter of the documented convention while keeping its intent, and because the constraint that forced it is a property of the tooling that the next study will hit too. Any reader of the facet table needs to know that 'setting' and 'setting_fulltext' are two passes over one axis and not two axes, or the corpus table will report an eighth facet that does not exist.

### The setting value list has no home for scripted multi-turn probes
_2026-09-04T14:08:59Z · methodology_choice · proposed by user_

The full-text recode surfaced a design the frozen setting scheme does not cover: a benchmark that sends the model a fixed, pre-written follow-up turn (a scripted rebuttal or pushback) to elicit sycophancy. Six of the 52 papers read in full turn on this. None of 'agentic', 'multi_agent', 'llm_as_judge' or 'human_ai' fits — there is no tool use, no second model, no scoring of candidates and no person in the loop — so the value list forces 'single_model', and the coders recorded these as borderline. The axis was not widened: it was frozen before classification and widening it now would make the abstract and full-text passes incomparable, which is the one thing the recode exists to measure. Recorded as a limitation instead, in Threats to Validity under descriptive validity.

**Rationale:** The scheme limitation inflates the reported pass-to-pass stability, because six papers had nowhere else the list would let them go. It does not affect the agentic count the recode was run to test — those papers use no tools and involve no second model under any reading — but a reader who saw the stability figure without this would over-read it. A future map of this literature should carry a multi-turn or scripted-interlocutor value on the setting axis; it is the dominant benchmark design in the sycophancy stratum and the current list makes it invisible.

## Search strategy

### Three providers, cap-bound runs counted
_2026-08-29T19:34:47Z · search_strategy · proposed by user_

Providers: arxiv, openalex, semantic. Paginated; the number of queries that returned strictly fewer results than their cap is recorded as the coverage evidence.

**Rationale:** A capped harvest is a top-k slice of a relevance ranking. Counting how many queries were cap-bound is the cheapest available measurement of whether the corpus is a sample of the field or close to an enumeration of it.

### Declared query set, 18 queries in three groups
_2026-08-29T19:34:47Z · keyword_set · proposed by user_

Group A, the construct: cognitive bias / cognitive biases / heuristics and biases / irrationality-rationality in decision making / debiasing. Group B, individually named biases from the heuristics-and-biases literature: anchoring, framing, confirmation, sunk cost and loss aversion, availability and representativeness, overconfidence and calibration, sycophancy, status quo and default effect, conjunction fallacy and base-rate neglect. Group C, the settings: LLM-as-judge position/verbosity/self-preference, agents and multi-agent decision making, behavioural-economics experiments. Full list in scripts/cogbias/10-search.sh.

**Rationale:** Named biases are queried individually because a generic 'cognitive bias' query ranks them below whatever a provider takes 'bias' to mean, and in this literature that is overwhelmingly social bias. The named list is a recall device for retrieval only. It does not bound the map's topical axis: the scope filter keeps any record matching a generic cognitive-bias phrase whether or not it names a bias on this list, so a bias nobody thought to query can still enter the corpus and become a row.

### Search 1 on 'LLM cognitive bias map' (arxiv)
_2026-08-29T19:35:06Z · search_strategy · proposed by user_

providers=arxiv; query=cognitive bias large language models; years=2022-0; max_results=100; hits=100; new=100

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 100, so this is top-100-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 2 on 'LLM cognitive bias map' (openalex)
_2026-08-29T19:35:08Z · search_strategy · proposed by user_

providers=openalex; query=cognitive bias large language models; years=2022-0; max_results=100; hits=100; new=100

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 100, so this is top-100-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 3 on 'LLM cognitive bias map' (semantic)
_2026-08-29T19:35:44Z · search_strategy · proposed by user_

providers=semantic; query=cognitive bias large language models; years=2022-0; max_results=50; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 4 on 'LLM cognitive bias map' (pubmed)
_2026-08-29T19:35:47Z · search_strategy · proposed by user_

providers=pubmed; query=cognitive bias large language models; years=2022-0; max_results=50; hits=50; new=50

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 50, so this is top-50-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 5 on 'LLM cognitive bias map' (arxiv)
_2026-08-29T19:35:48Z · search_strategy · proposed by user_

providers=arxiv; query=cognitive biases LLM benchmark evaluation; years=2022-0; max_results=100; hits=100; new=96

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 100, so this is top-100-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 6 on 'LLM cognitive bias map' (openalex)
_2026-08-29T19:35:50Z · search_strategy · proposed by user_

providers=openalex; query=cognitive biases LLM benchmark evaluation; years=2022-0; max_results=100; hits=100; new=64

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 100, so this is top-100-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 7 on 'LLM cognitive bias map' (semantic)
_2026-08-29T19:35:58Z · search_strategy · proposed by user_

providers=semantic; query=cognitive biases LLM benchmark evaluation; years=2022-0; max_results=50; hits=50; new=37

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 50, so this is top-50-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 8 on 'LLM cognitive bias map' (pubmed)
_2026-08-29T19:35:59Z · search_strategy · proposed by user_

providers=pubmed; query=cognitive biases LLM benchmark evaluation; years=2022-0; max_results=50; hits=7; new=5

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 9 on 'LLM cognitive bias map' (arxiv)
_2026-08-29T19:35:59Z · search_strategy · proposed by user_

providers=arxiv; query=cognitive bias mitigation large language model; years=2022-0; max_results=100; hits=100; new=37

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 100, so this is top-100-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 10 on 'LLM cognitive bias map' (openalex)
_2026-08-29T19:36:02Z · search_strategy · proposed by user_

providers=openalex; query=cognitive bias mitigation large language model; years=2022-0; max_results=100; hits=100; new=25

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 100, so this is top-100-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 11 on 'LLM cognitive bias map' (semantic)
_2026-08-29T19:36:04Z · search_strategy · proposed by user_

providers=semantic; query=cognitive bias mitigation large language model; years=2022-0; max_results=50; hits=50; new=41

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 50, so this is top-50-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 12 on 'LLM cognitive bias map' (pubmed)
_2026-08-29T19:36:07Z · search_strategy · proposed by user_

providers=pubmed; query=cognitive bias mitigation large language model; years=2022-0; max_results=50; hits=27; new=16

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 13 on 'LLM cognitive bias map' (arxiv)
_2026-08-29T19:36:08Z · search_strategy · proposed by user_

providers=arxiv; query=debiasing cognitive bias language model reasoning; years=2022-0; max_results=100; hits=100; new=54

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 100, so this is top-100-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 14 on 'LLM cognitive bias map' (openalex)
_2026-08-29T19:36:10Z · search_strategy · proposed by user_

providers=openalex; query=debiasing cognitive bias language model reasoning; years=2022-0; max_results=100; hits=100; new=75

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 100, so this is top-100-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 15 on 'LLM cognitive bias map' (semantic)
_2026-08-29T19:36:47Z · search_strategy · proposed by user_

providers=semantic; query=debiasing cognitive bias language model reasoning; years=2022-0; max_results=50; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 16 on 'LLM cognitive bias map' (pubmed)
_2026-08-29T19:36:49Z · search_strategy · proposed by user_

providers=pubmed; query=debiasing cognitive bias language model reasoning; years=2022-0; max_results=50; hits=1; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 17 on 'LLM cognitive bias map' (arxiv)
_2026-08-29T19:37:08Z · search_strategy · proposed by user_

providers=arxiv; query=irrationality rationality large language models decision making; years=2022-0; max_results=100; hits=100; new=25

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 100, so this is top-100-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 18 on 'LLM cognitive bias map' (openalex)
_2026-08-29T19:37:10Z · search_strategy · proposed by user_

providers=openalex; query=irrationality rationality large language models decision making; years=2022-0; max_results=100; hits=100; new=92

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 100, so this is top-100-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 19 on 'LLM cognitive bias map' (semantic)
_2026-08-29T19:37:13Z · search_strategy · proposed by user_

providers=semantic; query=irrationality rationality large language models decision making; years=2022-0; max_results=50; hits=50; new=47

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 50, so this is top-50-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 20 on 'LLM cognitive bias map' (pubmed)
_2026-08-29T19:37:14Z · search_strategy · proposed by user_

providers=pubmed; query=irrationality rationality large language models decision making; years=2022-0; max_results=50; hits=1; new=1

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 21 on 'LLM cognitive bias map' (arxiv)
_2026-08-29T19:37:30Z · search_strategy · proposed by user_

providers=arxiv; query=heuristics and biases large language model judgment; years=2022-0; max_results=100; hits=100; new=35

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 100, so this is top-100-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 22 on 'LLM cognitive bias map' (openalex)
_2026-08-29T19:37:35Z · search_strategy · proposed by user_

providers=openalex; query=heuristics and biases large language model judgment; years=2022-0; max_results=100; hits=100; new=70

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 100, so this is top-100-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 23 on 'LLM cognitive bias map' (semantic)
_2026-08-29T19:37:45Z · search_strategy · proposed by user_

providers=semantic; query=heuristics and biases large language model judgment; years=2022-0; max_results=50; hits=50; new=43

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 50, so this is top-50-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 24 on 'LLM cognitive bias map' (pubmed)
_2026-08-29T19:37:46Z · search_strategy · proposed by user_

providers=pubmed; query=heuristics and biases large language model judgment; years=2022-0; max_results=50; hits=6; new=2

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 25 on 'LLM cognitive bias map' (arxiv)
_2026-08-29T19:37:49Z · search_strategy · proposed by user_

providers=arxiv; query=anchoring effect large language model; years=2022-0; max_results=100; hits=100; new=10

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 100, so this is top-100-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 26 on 'LLM cognitive bias map' (openalex)
_2026-08-29T19:37:52Z · search_strategy · proposed by user_

providers=openalex; query=anchoring effect large language model; years=2022-0; max_results=100; hits=100; new=78

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 100, so this is top-100-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 27 on 'LLM cognitive bias map' (semantic)
_2026-08-29T19:38:29Z · search_strategy · proposed by user_

providers=semantic; query=anchoring effect large language model; years=2022-0; max_results=50; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 28 on 'LLM cognitive bias map' (pubmed)
_2026-08-29T19:38:31Z · search_strategy · proposed by user_

providers=pubmed; query=anchoring effect large language model; years=2022-0; max_results=50; hits=50; new=47

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 50, so this is top-50-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 29 on 'LLM cognitive bias map' (arxiv)
_2026-08-29T19:38:34Z · search_strategy · proposed by user_

providers=arxiv; query=framing effect large language model; years=2022-0; max_results=100; hits=100; new=5

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 100, so this is top-100-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 30 on 'LLM cognitive bias map' (openalex)
_2026-08-29T19:38:36Z · search_strategy · proposed by user_

providers=openalex; query=framing effect large language model; years=2022-0; max_results=100; hits=100; new=61

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 100, so this is top-100-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 31 on 'LLM cognitive bias map' (semantic)
_2026-08-29T19:39:12Z · search_strategy · proposed by user_

providers=semantic; query=framing effect large language model; years=2022-0; max_results=50; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 32 on 'LLM cognitive bias map' (pubmed)
_2026-08-29T19:39:14Z · search_strategy · proposed by user_

providers=pubmed; query=framing effect large language model; years=2022-0; max_results=50; hits=50; new=45

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 50, so this is top-50-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 33 on 'LLM cognitive bias map' (arxiv)
_2026-08-29T19:39:16Z · search_strategy · proposed by user_

providers=arxiv; query=confirmation bias large language model; years=2022-0; max_results=100; hits=100; new=7

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 100, so this is top-100-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 34 on 'LLM cognitive bias map' (openalex)
_2026-08-29T19:39:19Z · search_strategy · proposed by user_

providers=openalex; query=confirmation bias large language model; years=2022-0; max_results=100; hits=100; new=64

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 100, so this is top-100-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 35 on 'LLM cognitive bias map' (semantic)
_2026-08-29T19:39:55Z · search_strategy · proposed by user_

providers=semantic; query=confirmation bias large language model; years=2022-0; max_results=50; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 36 on 'LLM cognitive bias map' (pubmed)
_2026-08-29T19:39:58Z · search_strategy · proposed by user_

providers=pubmed; query=confirmation bias large language model; years=2022-0; max_results=50; hits=50; new=43

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 50, so this is top-50-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 37 on 'LLM cognitive bias map' (arxiv)
_2026-08-29T19:40:00Z · search_strategy · proposed by user_

providers=arxiv; query=sunk cost fallacy loss aversion language model; years=2022-0; max_results=100; hits=100; new=59

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 100, so this is top-100-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 38 on 'LLM cognitive bias map' (openalex)
_2026-08-29T19:40:03Z · search_strategy · proposed by user_

providers=openalex; query=sunk cost fallacy loss aversion language model; years=2022-0; max_results=100; hits=100; new=98

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 100, so this is top-100-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 39 on 'LLM cognitive bias map' (semantic)
_2026-08-29T19:40:39Z · search_strategy · proposed by user_

providers=semantic; query=sunk cost fallacy loss aversion language model; years=2022-0; max_results=50; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 40 on 'LLM cognitive bias map' (pubmed)
_2026-08-29T19:40:40Z · search_strategy · proposed by user_

providers=pubmed; query=sunk cost fallacy loss aversion language model; years=2022-0; max_results=50; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 41 on 'LLM cognitive bias map' (arxiv)
_2026-08-29T19:40:41Z · search_strategy · proposed by user_

providers=arxiv; query=availability heuristic representativeness bias LLM; years=2022-0; max_results=100; hits=100; new=70

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 100, so this is top-100-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 42 on 'LLM cognitive bias map' (openalex)
_2026-08-29T19:40:43Z · search_strategy · proposed by user_

providers=openalex; query=availability heuristic representativeness bias LLM; years=2022-0; max_results=100; hits=100; new=69

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 100, so this is top-100-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 43 on 'LLM cognitive bias map' (semantic)
_2026-08-29T19:41:09Z · search_strategy · proposed by user_

providers=semantic; query=availability heuristic representativeness bias LLM; years=2022-0; max_results=50; hits=50; new=46

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 50, so this is top-50-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 44 on 'LLM cognitive bias map' (pubmed)
_2026-08-29T19:41:10Z · search_strategy · proposed by user_

providers=pubmed; query=availability heuristic representativeness bias LLM; years=2022-0; max_results=50; hits=1; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 45 on 'LLM cognitive bias map' (arxiv)
_2026-08-29T19:41:27Z · search_strategy · proposed by user_

providers=arxiv; query=overconfidence bias calibration large language model; years=2022-0; max_results=100; hits=100; new=15

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 100, so this is top-100-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 46 on 'LLM cognitive bias map' (openalex)
_2026-08-29T19:41:29Z · search_strategy · proposed by user_

providers=openalex; query=overconfidence bias calibration large language model; years=2022-0; max_results=100; hits=100; new=82

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 100, so this is top-100-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 47 on 'LLM cognitive bias map' (semantic)
_2026-08-29T19:41:48Z · search_strategy · proposed by user_

providers=semantic; query=overconfidence bias calibration large language model; years=2022-0; max_results=50; hits=50; new=36

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 50, so this is top-50-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 48 on 'LLM cognitive bias map' (pubmed)
_2026-08-29T19:41:49Z · search_strategy · proposed by user_

providers=pubmed; query=overconfidence bias calibration large language model; years=2022-0; max_results=50; hits=1; new=1

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 49 on 'LLM cognitive bias map' (arxiv)
_2026-08-29T19:41:51Z · search_strategy · proposed by user_

providers=arxiv; query=sycophancy large language model agreement bias; years=2022-0; max_results=100; hits=100; new=22

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 100, so this is top-100-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 50 on 'LLM cognitive bias map' (openalex)
_2026-08-29T19:41:52Z · search_strategy · proposed by user_

providers=openalex; query=sycophancy large language model agreement bias; years=2022-0; max_results=100; hits=100; new=79

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 100, so this is top-100-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 51 on 'LLM cognitive bias map' (semantic)
_2026-08-29T19:42:28Z · search_strategy · proposed by user_

providers=semantic; query=sycophancy large language model agreement bias; years=2022-0; max_results=50; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 52 on 'LLM cognitive bias map' (pubmed)
_2026-08-29T19:42:29Z · search_strategy · proposed by user_

providers=pubmed; query=sycophancy large language model agreement bias; years=2022-0; max_results=50; hits=1; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 53 on 'LLM cognitive bias map' (arxiv)
_2026-08-29T19:42:31Z · search_strategy · proposed by user_

providers=arxiv; query=status quo bias default effect LLM decision; years=2022-0; max_results=100; hits=100; new=43

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 100, so this is top-100-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 54 on 'LLM cognitive bias map' (openalex)
_2026-08-29T19:42:33Z · search_strategy · proposed by user_

providers=openalex; query=status quo bias default effect LLM decision; years=2022-0; max_results=100; hits=100; new=76

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 100, so this is top-100-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 55 on 'LLM cognitive bias map' (semantic)
_2026-08-29T19:43:09Z · search_strategy · proposed by user_

providers=semantic; query=status quo bias default effect LLM decision; years=2022-0; max_results=50; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 56 on 'LLM cognitive bias map' (pubmed)
_2026-08-29T19:43:09Z · search_strategy · proposed by user_

providers=pubmed; query=status quo bias default effect LLM decision; years=2022-0; max_results=50; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 57 on 'LLM cognitive bias map' (arxiv)
_2026-08-29T19:43:11Z · search_strategy · proposed by user_

providers=arxiv; query=conjunction fallacy base rate neglect language model; years=2022-0; max_results=100; hits=100; new=23

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 100, so this is top-100-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 58 on 'LLM cognitive bias map' (openalex)
_2026-08-29T19:43:13Z · search_strategy · proposed by user_

providers=openalex; query=conjunction fallacy base rate neglect language model; years=2022-0; max_results=100; hits=100; new=88

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 100, so this is top-100-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 59 on 'LLM cognitive bias map' (semantic)
_2026-08-29T19:43:15Z · search_strategy · proposed by user_

providers=semantic; query=conjunction fallacy base rate neglect language model; years=2022-0; max_results=50; hits=50; new=47

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 50, so this is top-50-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 60 on 'LLM cognitive bias map' (pubmed)
_2026-08-29T19:43:15Z · search_strategy · proposed by user_

providers=pubmed; query=conjunction fallacy base rate neglect language model; years=2022-0; max_results=50; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 61 on 'LLM cognitive bias map' (arxiv)
_2026-08-29T19:43:18Z · search_strategy · proposed by user_

providers=arxiv; query=LLM as judge position bias verbosity bias self-preference; years=2022-0; max_results=100; hits=100; new=46

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 100, so this is top-100-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 62 on 'LLM cognitive bias map' (openalex)
_2026-08-29T19:43:19Z · search_strategy · proposed by user_

providers=openalex; query=LLM as judge position bias verbosity bias self-preference; years=2022-0; max_results=100; hits=100; new=70

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 100, so this is top-100-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 63 on 'LLM cognitive bias map' (semantic)
_2026-08-29T19:43:56Z · search_strategy · proposed by user_

providers=semantic; query=LLM as judge position bias verbosity bias self-preference; years=2022-0; max_results=50; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 64 on 'LLM cognitive bias map' (pubmed)
_2026-08-29T19:43:56Z · search_strategy · proposed by user_

providers=pubmed; query=LLM as judge position bias verbosity bias self-preference; years=2022-0; max_results=50; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 65 on 'LLM cognitive bias map' (arxiv)
_2026-08-29T19:43:58Z · search_strategy · proposed by user_

providers=arxiv; query=cognitive bias LLM agents multi-agent decision making; years=2022-0; max_results=100; hits=100; new=91

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 100, so this is top-100-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 66 on 'LLM cognitive bias map' (openalex)
_2026-08-29T19:44:00Z · search_strategy · proposed by user_

providers=openalex; query=cognitive bias LLM agents multi-agent decision making; years=2022-0; max_results=100; hits=100; new=58

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 100, so this is top-100-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 67 on 'LLM cognitive bias map' (semantic)
_2026-08-29T19:44:36Z · search_strategy · proposed by user_

providers=semantic; query=cognitive bias LLM agents multi-agent decision making; years=2022-0; max_results=50; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 68 on 'LLM cognitive bias map' (pubmed)
_2026-08-29T19:44:37Z · search_strategy · proposed by user_

providers=pubmed; query=cognitive bias LLM agents multi-agent decision making; years=2022-0; max_results=50; hits=1; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 69 on 'LLM cognitive bias map' (arxiv)
_2026-08-29T19:44:39Z · search_strategy · proposed by user_

providers=arxiv; query=behavioral economics experiments large language models; years=2022-0; max_results=100; hits=100; new=18

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 100, so this is top-100-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 70 on 'LLM cognitive bias map' (openalex)
_2026-08-29T19:44:41Z · search_strategy · proposed by user_

providers=openalex; query=behavioral economics experiments large language models; years=2022-0; max_results=100; hits=100; new=56

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 100, so this is top-100-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 71 on 'LLM cognitive bias map' (semantic)
_2026-08-29T19:45:18Z · search_strategy · proposed by user_

providers=semantic; query=behavioral economics experiments large language models; years=2022-0; max_results=50; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 72 on 'LLM cognitive bias map' (pubmed)
_2026-08-29T19:45:19Z · search_strategy · proposed by user_

providers=pubmed; query=behavioral economics experiments large language models; years=2022-0; max_results=50; hits=4; new=4

**Rationale:** Search strategy recorded at run time for reproducibility.

### Depth probe: arxiv and openalex re-run at cap 300, threshold declared first
_2026-08-29T19:46:03Z · search_strategy · proposed by user_

Every arxiv run (19/19) and every openalex run (19/19) returned exactly its 100-record cap, so at depth 100 the corpus is a top-k slice of two relevance rankings and nothing in the data says what rank 101 held. Both are re-run at cap 300. THRESHOLD, DECLARED BEFORE THE RUN: if the deeper pass adds fewer than 15 percent new records that survive the automated scope filter, the corpus is treated as close to saturated at this query set and depth 100 is reported as sufficient; if it adds 15 percent or more, depth 300 becomes the operating depth and the shallower pass is discarded. Semantic Scholar is separately re-run because it answers a rate-limited request with an empty result set rather than an error, which is indistinguishable from a genuine zero.

**Rationale:** A capped harvest is a sample of a ranker before it is a sample of a field, and the count of cap-bound runs is the only coverage evidence a database-only search has. Re-running deeper either grows the corpus, which we needed to know, or returns little that survives screening, which is itself a finding and a far stronger statement than 'this is a relevance-ranked sample, believe nothing'. The threshold is stated in advance so the verdict is not chosen after seeing the number, and it is set on scope-filter survivors rather than raw records because both providers return loose OR matches at depth.

### Search 73 on 'LLM cognitive bias map' (semantic)
_2026-08-29T19:46:33Z · search_strategy · proposed by user_

providers=semantic; query=cognitive bias large language models; years=2022-0; max_results=50; hits=50; new=24

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 50, so this is top-50-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 74 on 'LLM cognitive bias map' (semantic)
_2026-08-29T19:46:58Z · search_strategy · proposed by user_

providers=semantic; query=debiasing cognitive bias language model reasoning; years=2022-0; max_results=50; hits=50; new=34

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 50, so this is top-50-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 75 on 'LLM cognitive bias map' (semantic)
_2026-08-29T19:47:43Z · search_strategy · proposed by user_

providers=semantic; query=anchoring effect large language model; years=2022-0; max_results=50; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 76 on 'LLM cognitive bias map' (semantic)
_2026-08-29T19:48:46Z · search_strategy · proposed by user_

providers=semantic; query=anchoring effect large language model; years=2022-0; max_results=50; hits=50; new=43

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 50, so this is top-50-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 77 on 'LLM cognitive bias map' (semantic)
_2026-08-29T19:49:30Z · search_strategy · proposed by user_

providers=semantic; query=framing effect large language model; years=2022-0; max_results=50; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 78 on 'LLM cognitive bias map' (semantic)
_2026-08-29T19:50:52Z · search_strategy · proposed by user_

providers=semantic; query=framing effect large language model; years=2022-0; max_results=50; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 79 on 'LLM cognitive bias map' (semantic)
_2026-08-29T19:52:13Z · search_strategy · proposed by user_

providers=semantic; query=framing effect large language model; years=2022-0; max_results=50; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 80 on 'LLM cognitive bias map' (semantic)
_2026-08-29T19:52:24Z · search_strategy · proposed by user_

providers=semantic; query=confirmation bias large language model; years=2022-0; max_results=50; hits=50; new=29

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 50, so this is top-50-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 81 on 'LLM cognitive bias map' (semantic)
_2026-08-29T19:53:08Z · search_strategy · proposed by user_

providers=semantic; query=sunk cost fallacy loss aversion language model; years=2022-0; max_results=50; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 82 on 'LLM cognitive bias map' (semantic)
_2026-08-29T19:54:30Z · search_strategy · proposed by user_

providers=semantic; query=sunk cost fallacy loss aversion language model; years=2022-0; max_results=50; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 83 on 'LLM cognitive bias map' (semantic)
_2026-08-29T19:55:51Z · search_strategy · proposed by user_

providers=semantic; query=sunk cost fallacy loss aversion language model; years=2022-0; max_results=50; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 84 on 'LLM cognitive bias map' (semantic)
_2026-08-29T19:56:09Z · search_strategy · proposed by user_

providers=semantic; query=sycophancy large language model agreement bias; years=2022-0; max_results=50; hits=50; new=15

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 50, so this is top-50-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 85 on 'LLM cognitive bias map' (semantic)
_2026-08-29T19:56:53Z · search_strategy · proposed by user_

providers=semantic; query=status quo bias default effect LLM decision; years=2022-0; max_results=50; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 86 on 'LLM cognitive bias map' (semantic)
_2026-08-29T19:57:39Z · search_strategy · proposed by user_

providers=semantic; query=status quo bias default effect LLM decision; years=2022-0; max_results=50; hits=50; new=46

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 50, so this is top-50-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 87 on 'LLM cognitive bias map' (semantic)
_2026-08-29T19:58:24Z · search_strategy · proposed by user_

providers=semantic; query=LLM as judge position bias verbosity bias self-preference; years=2022-0; max_results=50; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 88 on 'LLM cognitive bias map' (semantic)
_2026-08-29T19:59:45Z · search_strategy · proposed by user_

providers=semantic; query=LLM as judge position bias verbosity bias self-preference; years=2022-0; max_results=50; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 89 on 'LLM cognitive bias map' (semantic)
_2026-08-29T20:01:07Z · search_strategy · proposed by user_

providers=semantic; query=LLM as judge position bias verbosity bias self-preference; years=2022-0; max_results=50; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 90 on 'LLM cognitive bias map' (semantic)
_2026-08-29T20:01:52Z · search_strategy · proposed by user_

providers=semantic; query=cognitive bias LLM agents multi-agent decision making; years=2022-0; max_results=50; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 91 on 'LLM cognitive bias map' (semantic)
_2026-08-29T20:03:14Z · search_strategy · proposed by user_

providers=semantic; query=cognitive bias LLM agents multi-agent decision making; years=2022-0; max_results=50; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 92 on 'LLM cognitive bias map' (semantic)
_2026-08-29T20:04:35Z · search_strategy · proposed by user_

providers=semantic; query=cognitive bias LLM agents multi-agent decision making; years=2022-0; max_results=50; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 93 on 'LLM cognitive bias map' (semantic)
_2026-08-29T20:05:20Z · search_strategy · proposed by user_

providers=semantic; query=behavioral economics experiments large language models; years=2022-0; max_results=50; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 94 on 'LLM cognitive bias map' (semantic)
_2026-08-29T20:06:41Z · search_strategy · proposed by user_

providers=semantic; query=behavioral economics experiments large language models; years=2022-0; max_results=50; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 95 on 'LLM cognitive bias map' (semantic)
_2026-08-29T20:08:03Z · search_strategy · proposed by user_

providers=semantic; query=behavioral economics experiments large language models; years=2022-0; max_results=50; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Identification complete: 72 runs, 53 cap-bound, 4500 gross hits
_2026-08-29T20:10:58Z · search_strategy · proposed by user_

Four digital libraries, 18 queries each, 72 (query, provider) runs. arxiv 18/18 cap-bound at 100, openalex 18/18 cap-bound at 100, semantic 13/18 cap-bound at 50 with 5 zero-result runs, pubmed 4/18 cap-bound at 50 with 4 zero-result runs. 4500 gross hits. The 11 zero-result semantic runs recorded on the first pass were rate limiting, not absence: Semantic Scholar answers a throttled request with an empty result set rather than an error. Spacing the calls and retrying recovered 6 of them. The 5 that remained were each re-issued by hand, in isolation, after a pause, and returned zero again - so they are genuine misses of a strict query parser, not throttling.

**Rationale:** A zero that is actually a rate limit, reported as a zero, is a false statement about coverage, and coverage is the only thing a database-only search has to defend. The distinction cost two minutes to check and is not recoverable after the fact.

### Scope filter: 2763 identified, 521 to screening
_2026-08-29T20:22:06Z · search_strategy · proposed by user_

4500 gross hits across 72 runs deduplicated to 2763 stored records. The automated scope filter - one criterion, applied to title and abstract - passed 550 and dropped 2213. 29 title-identical duplicates were then collapsed to one record each, leaving 521 records entering screening. Of the 550 that passed, 143 passed only on the generic branch (a cognitive-bias phrase with no named bias), 298 only on a named bias, and 109 on both. 249 abstracts were backfilled from the database for records the dry-run capture pass missed; 84 records have no abstract from any source and were filtered on title alone. 74 title-identical groups exist across the whole 2763-record corpus, of which 29 fell inside the scope survivors; all are recorded in duplicates.json.

**Rationale:** 521 is below the declared 600-record screening cap, so no sampling is applied and the whole surviving set is screened - which removes the sampling limitation the design had budgeted for. The 143 generic-branch-only survivors are the evidence that the named-bias term list is not bounding the corpus: had the filter been the term list alone, those 143 records could never have entered, and the map's answer to 'which biases are studied' would have been a projection of the query set.

### Depth probe verdict: 66% new survivors, depth 100 rejected
_2026-08-29T20:25:18Z · search_strategy · proposed by user_

The probe re-issued all 18 queries against arxiv and openalex as dry runs. Requested cap 300; phd clamps both providers to 200 (cli/phd/internal/search/arxiv.go:29, openalex.go:35), so the delivered depth was 200. Scope-filter survivors: 335 at depth 100, 556 at depth 200, 221 of them new - 66 percent, against a threshold of 15 percent declared before the run. Depth 200 becomes the operating depth and the depth-100 pass is superseded. Note the finding is bounded by the tool: every arxiv run returned exactly 200 at depth 200, so the corpus is still a top-k slice, now of a deeper ranking. Nothing in the data says what rank 201 holds.

**Rationale:** Doubling depth returned two thirds again as many in-scope papers, which is not the profile of a saturated query set. Had the threshold been chosen after seeing 66 percent it would have proved nothing; declared first, it makes the verdict a test the design could have failed. The residual limitation - that 200 is the tool's ceiling and every arxiv run binds against it - is stated rather than closed, because closing it needs cursor pagination the CLI does not implement.

### Search 96 on 'LLM cognitive bias map' (arxiv)
_2026-08-29T20:25:31Z · search_strategy · proposed by user_

providers=arxiv; query=cognitive bias large language models; years=2022-0; max_results=200; hits=200; new=37

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 200, so this is top-200-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 97 on 'LLM cognitive bias map' (openalex)
_2026-08-29T20:25:34Z · search_strategy · proposed by user_

providers=openalex; query=cognitive bias large language models; years=2022-0; max_results=200; hits=200; new=34

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 200, so this is top-200-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 98 on 'LLM cognitive bias map' (semantic)
_2026-08-29T20:25:59Z · search_strategy · proposed by user_

providers=semantic; query=cognitive bias large language models; years=2022-0; max_results=100; hits=100; new=34

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 100, so this is top-100-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 99 on 'LLM cognitive bias map' (pubmed)
_2026-08-29T20:26:01Z · search_strategy · proposed by user_

providers=pubmed; query=cognitive bias large language models; years=2022-0; max_results=200; hits=147; new=61

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 100 on 'LLM cognitive bias map' (arxiv)
_2026-08-29T20:26:02Z · search_strategy · proposed by user_

providers=arxiv; query=cognitive biases LLM benchmark evaluation; years=2022-0; max_results=200; hits=200; new=85

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 200, so this is top-200-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 101 on 'LLM cognitive bias map' (openalex)
_2026-08-29T20:26:05Z · search_strategy · proposed by user_

providers=openalex; query=cognitive biases LLM benchmark evaluation; years=2022-0; max_results=200; hits=200; new=51

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 200, so this is top-200-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 102 on 'LLM cognitive bias map' (semantic)
_2026-08-29T20:26:22Z · search_strategy · proposed by user_

providers=semantic; query=cognitive biases LLM benchmark evaluation; years=2022-0; max_results=100; hits=100; new=36

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 100, so this is top-100-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 103 on 'LLM cognitive bias map' (pubmed)
_2026-08-29T20:26:22Z · search_strategy · proposed by user_

providers=pubmed; query=cognitive biases LLM benchmark evaluation; years=2022-0; max_results=200; hits=7; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 104 on 'LLM cognitive bias map' (arxiv)
_2026-08-29T20:26:23Z · search_strategy · proposed by user_

providers=arxiv; query=cognitive bias mitigation large language model; years=2022-0; max_results=200; hits=200; new=31

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 200, so this is top-200-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 105 on 'LLM cognitive bias map' (openalex)
_2026-08-29T20:26:26Z · search_strategy · proposed by user_

providers=openalex; query=cognitive bias mitigation large language model; years=2022-0; max_results=200; hits=200; new=23

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 200, so this is top-200-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 106 on 'LLM cognitive bias map' (semantic)
_2026-08-29T20:27:10Z · search_strategy · proposed by user_

providers=semantic; query=cognitive bias mitigation large language model; years=2022-0; max_results=100; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 107 on 'LLM cognitive bias map' (semantic)
_2026-08-29T20:28:32Z · search_strategy · proposed by user_

providers=semantic; query=cognitive bias mitigation large language model; years=2022-0; max_results=100; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 108 on 'LLM cognitive bias map' (semantic)
_2026-08-29T20:29:27Z · search_strategy · proposed by user_

providers=semantic; query=cognitive bias mitigation large language model; years=2022-0; max_results=100; hits=100; new=21

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 100, so this is top-100-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 109 on 'LLM cognitive bias map' (pubmed)
_2026-08-29T20:29:28Z · search_strategy · proposed by user_

providers=pubmed; query=cognitive bias mitigation large language model; years=2022-0; max_results=200; hits=27; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 110 on 'LLM cognitive bias map' (arxiv)
_2026-08-29T20:29:28Z · search_strategy · proposed by user_

providers=arxiv; query=debiasing cognitive bias language model reasoning; years=2022-0; max_results=200; hits=200; new=59

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 200, so this is top-200-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 111 on 'LLM cognitive bias map' (openalex)
_2026-08-29T20:29:31Z · search_strategy · proposed by user_

providers=openalex; query=debiasing cognitive bias language model reasoning; years=2022-0; max_results=200; hits=200; new=86

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 200, so this is top-200-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 112 on 'LLM cognitive bias map' (semantic)
_2026-08-29T20:30:16Z · search_strategy · proposed by user_

providers=semantic; query=debiasing cognitive bias language model reasoning; years=2022-0; max_results=100; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 113 on 'LLM cognitive bias map' (semantic)
_2026-08-29T20:31:37Z · search_strategy · proposed by user_

providers=semantic; query=debiasing cognitive bias language model reasoning; years=2022-0; max_results=100; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 114 on 'LLM cognitive bias map' (semantic)
_2026-08-29T20:32:59Z · search_strategy · proposed by user_

providers=semantic; query=debiasing cognitive bias language model reasoning; years=2022-0; max_results=100; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 115 on 'LLM cognitive bias map' (pubmed)
_2026-08-29T20:33:00Z · search_strategy · proposed by user_

providers=pubmed; query=debiasing cognitive bias language model reasoning; years=2022-0; max_results=200; hits=1; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 116 on 'LLM cognitive bias map' (arxiv)
_2026-08-29T20:33:01Z · search_strategy · proposed by user_

providers=arxiv; query=irrationality rationality large language models decision making; years=2022-0; max_results=200; hits=200; new=39

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 200, so this is top-200-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 117 on 'LLM cognitive bias map' (openalex)
_2026-08-29T20:33:05Z · search_strategy · proposed by user_

providers=openalex; query=irrationality rationality large language models decision making; years=2022-0; max_results=200; hits=200; new=87

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 200, so this is top-200-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 118 on 'LLM cognitive bias map' (semantic)
_2026-08-29T20:33:50Z · search_strategy · proposed by user_

providers=semantic; query=irrationality rationality large language models decision making; years=2022-0; max_results=100; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 119 on 'LLM cognitive bias map' (semantic)
_2026-08-29T20:35:11Z · search_strategy · proposed by user_

providers=semantic; query=irrationality rationality large language models decision making; years=2022-0; max_results=100; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 120 on 'LLM cognitive bias map' (semantic)
_2026-08-29T20:36:33Z · search_strategy · proposed by user_

providers=semantic; query=irrationality rationality large language models decision making; years=2022-0; max_results=100; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 121 on 'LLM cognitive bias map' (pubmed)
_2026-08-29T20:36:34Z · search_strategy · proposed by user_

providers=pubmed; query=irrationality rationality large language models decision making; years=2022-0; max_results=200; hits=1; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 122 on 'LLM cognitive bias map' (arxiv)
_2026-08-29T20:36:35Z · search_strategy · proposed by user_

providers=arxiv; query=heuristics and biases large language model judgment; years=2022-0; max_results=200; hits=200; new=41

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 200, so this is top-200-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 123 on 'LLM cognitive bias map' (openalex)
_2026-08-29T20:36:38Z · search_strategy · proposed by user_

providers=openalex; query=heuristics and biases large language model judgment; years=2022-0; max_results=200; hits=200; new=71

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 200, so this is top-200-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 124 on 'LLM cognitive bias map' (semantic)
_2026-08-29T20:37:22Z · search_strategy · proposed by user_

providers=semantic; query=heuristics and biases large language model judgment; years=2022-0; max_results=100; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 125 on 'LLM cognitive bias map' (semantic)
_2026-08-29T20:38:17Z · search_strategy · proposed by user_

providers=semantic; query=heuristics and biases large language model judgment; years=2022-0; max_results=100; hits=100; new=41

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 100, so this is top-100-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 126 on 'LLM cognitive bias map' (pubmed)
_2026-08-29T20:38:18Z · search_strategy · proposed by user_

providers=pubmed; query=heuristics and biases large language model judgment; years=2022-0; max_results=200; hits=6; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 127 on 'LLM cognitive bias map' (arxiv)
_2026-08-29T20:38:36Z · search_strategy · proposed by user_

providers=arxiv; query=anchoring effect large language model; years=2022-0; max_results=200; hits=200; new=34

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 200, so this is top-200-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 128 on 'LLM cognitive bias map' (openalex)
_2026-08-29T20:38:38Z · search_strategy · proposed by user_

providers=openalex; query=anchoring effect large language model; years=2022-0; max_results=200; hits=200; new=80

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 200, so this is top-200-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 129 on 'LLM cognitive bias map' (semantic)
_2026-08-29T20:39:23Z · search_strategy · proposed by user_

providers=semantic; query=anchoring effect large language model; years=2022-0; max_results=100; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 130 on 'LLM cognitive bias map' (semantic)
_2026-08-29T20:40:44Z · search_strategy · proposed by user_

providers=semantic; query=anchoring effect large language model; years=2022-0; max_results=100; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 131 on 'LLM cognitive bias map' (semantic)
_2026-08-29T20:41:35Z · search_strategy · proposed by user_

providers=semantic; query=anchoring effect large language model; years=2022-0; max_results=100; hits=100; new=40

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 100, so this is top-100-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 132 on 'LLM cognitive bias map' (pubmed)
_2026-08-29T20:41:37Z · search_strategy · proposed by user_

providers=pubmed; query=anchoring effect large language model; years=2022-0; max_results=200; hits=51; new=1

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 133 on 'LLM cognitive bias map' (arxiv)
_2026-08-29T20:41:37Z · search_strategy · proposed by user_

providers=arxiv; query=framing effect large language model; years=2022-0; max_results=200; hits=200; new=10

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 200, so this is top-200-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 134 on 'LLM cognitive bias map' (openalex)
_2026-08-29T20:41:40Z · search_strategy · proposed by user_

providers=openalex; query=framing effect large language model; years=2022-0; max_results=200; hits=200; new=67

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 200, so this is top-200-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 135 on 'LLM cognitive bias map' (semantic)
_2026-08-29T20:42:24Z · search_strategy · proposed by user_

providers=semantic; query=framing effect large language model; years=2022-0; max_results=100; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 136 on 'LLM cognitive bias map' (semantic)
_2026-08-29T20:43:45Z · search_strategy · proposed by user_

providers=semantic; query=framing effect large language model; years=2022-0; max_results=100; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 137 on 'LLM cognitive bias map' (semantic)
_2026-08-29T20:44:52Z · search_strategy · proposed by user_

providers=semantic; query=framing effect large language model; years=2022-0; max_results=100; hits=100; new=40

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 100, so this is top-100-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 138 on 'LLM cognitive bias map' (pubmed)
_2026-08-29T20:44:55Z · search_strategy · proposed by user_

providers=pubmed; query=framing effect large language model; years=2022-0; max_results=200; hits=110; new=54

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 139 on 'LLM cognitive bias map' (arxiv)
_2026-08-29T20:44:56Z · search_strategy · proposed by user_

providers=arxiv; query=confirmation bias large language model; years=2022-0; max_results=200; hits=200; new=20

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 200, so this is top-200-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 140 on 'LLM cognitive bias map' (openalex)
_2026-08-29T20:44:59Z · search_strategy · proposed by user_

providers=openalex; query=confirmation bias large language model; years=2022-0; max_results=200; hits=200; new=74

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 200, so this is top-200-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 141 on 'LLM cognitive bias map' (semantic)
_2026-08-29T20:45:21Z · search_strategy · proposed by user_

providers=semantic; query=confirmation bias large language model; years=2022-0; max_results=100; hits=100; new=19

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 100, so this is top-100-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 142 on 'LLM cognitive bias map' (pubmed)
_2026-08-29T20:45:23Z · search_strategy · proposed by user_

providers=pubmed; query=confirmation bias large language model; years=2022-0; max_results=200; hits=85; new=34

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 143 on 'LLM cognitive bias map' (arxiv)
_2026-08-29T20:45:24Z · search_strategy · proposed by user_

providers=arxiv; query=sunk cost fallacy loss aversion language model; years=2022-0; max_results=200; hits=200; new=50

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 200, so this is top-200-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 144 on 'LLM cognitive bias map' (openalex)
_2026-08-29T20:45:26Z · search_strategy · proposed by user_

providers=openalex; query=sunk cost fallacy loss aversion language model; years=2022-0; max_results=200; hits=161; new=58

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 145 on 'LLM cognitive bias map' (semantic)
_2026-08-29T20:46:11Z · search_strategy · proposed by user_

providers=semantic; query=sunk cost fallacy loss aversion language model; years=2022-0; max_results=100; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 146 on 'LLM cognitive bias map' (semantic)
_2026-08-29T20:47:32Z · search_strategy · proposed by user_

providers=semantic; query=sunk cost fallacy loss aversion language model; years=2022-0; max_results=100; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 147 on 'LLM cognitive bias map' (semantic)
_2026-08-29T20:48:54Z · search_strategy · proposed by user_

providers=semantic; query=sunk cost fallacy loss aversion language model; years=2022-0; max_results=100; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 148 on 'LLM cognitive bias map' (pubmed)
_2026-08-29T20:48:55Z · search_strategy · proposed by user_

providers=pubmed; query=sunk cost fallacy loss aversion language model; years=2022-0; max_results=200; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 149 on 'LLM cognitive bias map' (arxiv)
_2026-08-29T20:48:58Z · search_strategy · proposed by user_

providers=arxiv; query=availability heuristic representativeness bias LLM; years=2022-0; max_results=200; hits=200; new=71

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 200, so this is top-200-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 150 on 'LLM cognitive bias map' (openalex)
_2026-08-29T20:49:01Z · search_strategy · proposed by user_

providers=openalex; query=availability heuristic representativeness bias LLM; years=2022-0; max_results=200; hits=200; new=76

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 200, so this is top-200-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 151 on 'LLM cognitive bias map' (semantic)
_2026-08-29T20:49:45Z · search_strategy · proposed by user_

providers=semantic; query=availability heuristic representativeness bias LLM; years=2022-0; max_results=100; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 152 on 'LLM cognitive bias map' (semantic)
_2026-08-29T20:51:06Z · search_strategy · proposed by user_

providers=semantic; query=availability heuristic representativeness bias LLM; years=2022-0; max_results=100; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 153 on 'LLM cognitive bias map' (semantic)
_2026-08-29T20:52:00Z · search_strategy · proposed by user_

providers=semantic; query=availability heuristic representativeness bias LLM; years=2022-0; max_results=100; hits=100; new=43

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 100, so this is top-100-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 154 on 'LLM cognitive bias map' (pubmed)
_2026-08-29T20:52:01Z · search_strategy · proposed by user_

providers=pubmed; query=availability heuristic representativeness bias LLM; years=2022-0; max_results=200; hits=1; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 155 on 'LLM cognitive bias map' (arxiv)
_2026-08-29T20:52:03Z · search_strategy · proposed by user_

providers=arxiv; query=overconfidence bias calibration large language model; years=2022-0; max_results=200; hits=200; new=20

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 200, so this is top-200-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 156 on 'LLM cognitive bias map' (openalex)
_2026-08-29T20:52:06Z · search_strategy · proposed by user_

providers=openalex; query=overconfidence bias calibration large language model; years=2022-0; max_results=200; hits=200; new=78

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 200, so this is top-200-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 157 on 'LLM cognitive bias map' (semantic)
_2026-08-29T20:52:50Z · search_strategy · proposed by user_

providers=semantic; query=overconfidence bias calibration large language model; years=2022-0; max_results=100; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 158 on 'LLM cognitive bias map' (semantic)
_2026-08-29T20:54:12Z · search_strategy · proposed by user_

providers=semantic; query=overconfidence bias calibration large language model; years=2022-0; max_results=100; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 159 on 'LLM cognitive bias map' (semantic)
_2026-08-29T20:55:34Z · search_strategy · proposed by user_

providers=semantic; query=overconfidence bias calibration large language model; years=2022-0; max_results=100; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 160 on 'LLM cognitive bias map' (pubmed)
_2026-08-29T20:55:35Z · search_strategy · proposed by user_

providers=pubmed; query=overconfidence bias calibration large language model; years=2022-0; max_results=200; hits=1; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 161 on 'LLM cognitive bias map' (arxiv)
_2026-08-29T20:55:38Z · search_strategy · proposed by user_

providers=arxiv; query=sycophancy large language model agreement bias; years=2022-0; max_results=200; hits=200; new=15

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 200, so this is top-200-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 162 on 'LLM cognitive bias map' (openalex)
_2026-08-29T20:55:40Z · search_strategy · proposed by user_

providers=openalex; query=sycophancy large language model agreement bias; years=2022-0; max_results=200; hits=200; new=80

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 200, so this is top-200-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 163 on 'LLM cognitive bias map' (semantic)
_2026-08-29T20:56:25Z · search_strategy · proposed by user_

providers=semantic; query=sycophancy large language model agreement bias; years=2022-0; max_results=100; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 164 on 'LLM cognitive bias map' (semantic)
_2026-08-29T20:57:12Z · search_strategy · proposed by user_

providers=semantic; query=sycophancy large language model agreement bias; years=2022-0; max_results=100; hits=100; new=19

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 100, so this is top-100-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 165 on 'LLM cognitive bias map' (pubmed)
_2026-08-29T20:57:13Z · search_strategy · proposed by user_

providers=pubmed; query=sycophancy large language model agreement bias; years=2022-0; max_results=200; hits=1; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 166 on 'LLM cognitive bias map' (arxiv)
_2026-08-29T20:57:14Z · search_strategy · proposed by user_

providers=arxiv; query=status quo bias default effect LLM decision; years=2022-0; max_results=200; hits=200; new=30

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 200, so this is top-200-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 167 on 'LLM cognitive bias map' (openalex)
_2026-08-29T20:57:14Z · search_strategy · proposed by user_

providers=openalex; query=status quo bias default effect LLM decision; years=2022-0; max_results=200; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 168 on 'LLM cognitive bias map' (semantic)
_2026-08-29T20:57:58Z · search_strategy · proposed by user_

providers=semantic; query=status quo bias default effect LLM decision; years=2022-0; max_results=100; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 169 on 'LLM cognitive bias map' (semantic)
_2026-08-29T20:59:20Z · search_strategy · proposed by user_

providers=semantic; query=status quo bias default effect LLM decision; years=2022-0; max_results=100; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 170 on 'LLM cognitive bias map' (semantic)
_2026-08-29T21:00:42Z · search_strategy · proposed by user_

providers=semantic; query=status quo bias default effect LLM decision; years=2022-0; max_results=100; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 171 on 'LLM cognitive bias map' (pubmed)
_2026-08-29T21:00:42Z · search_strategy · proposed by user_

providers=pubmed; query=status quo bias default effect LLM decision; years=2022-0; max_results=200; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 172 on 'LLM cognitive bias map' (arxiv)
_2026-08-29T21:00:43Z · search_strategy · proposed by user_

providers=arxiv; query=conjunction fallacy base rate neglect language model; years=2022-0; max_results=200; hits=200; new=16

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 200, so this is top-200-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 173 on 'LLM cognitive bias map' (openalex)
_2026-08-29T21:00:44Z · search_strategy · proposed by user_

providers=openalex; query=conjunction fallacy base rate neglect language model; years=2022-0; max_results=200; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 174 on 'LLM cognitive bias map' (semantic)
_2026-08-29T21:01:28Z · search_strategy · proposed by user_

providers=semantic; query=conjunction fallacy base rate neglect language model; years=2022-0; max_results=100; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 175 on 'LLM cognitive bias map' (semantic)
_2026-08-29T21:02:50Z · search_strategy · proposed by user_

providers=semantic; query=conjunction fallacy base rate neglect language model; years=2022-0; max_results=100; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 176 on 'LLM cognitive bias map' (semantic)
_2026-08-29T21:04:11Z · search_strategy · proposed by user_

providers=semantic; query=conjunction fallacy base rate neglect language model; years=2022-0; max_results=100; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 177 on 'LLM cognitive bias map' (pubmed)
_2026-08-29T21:04:12Z · search_strategy · proposed by user_

providers=pubmed; query=conjunction fallacy base rate neglect language model; years=2022-0; max_results=200; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 178 on 'LLM cognitive bias map' (arxiv)
_2026-08-29T21:04:12Z · search_strategy · proposed by user_

providers=arxiv; query=LLM as judge position bias verbosity bias self-preference; years=2022-0; max_results=200; hits=200; new=59

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 200, so this is top-200-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 179 on 'LLM cognitive bias map' (openalex)
_2026-08-29T21:04:12Z · search_strategy · proposed by user_

providers=openalex; query=LLM as judge position bias verbosity bias self-preference; years=2022-0; max_results=200; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 180 on 'LLM cognitive bias map' (semantic)
_2026-08-29T21:04:57Z · search_strategy · proposed by user_

providers=semantic; query=LLM as judge position bias verbosity bias self-preference; years=2022-0; max_results=100; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 181 on 'LLM cognitive bias map' (semantic)
_2026-08-29T21:06:18Z · search_strategy · proposed by user_

providers=semantic; query=LLM as judge position bias verbosity bias self-preference; years=2022-0; max_results=100; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 182 on 'LLM cognitive bias map' (semantic)
_2026-08-29T21:07:40Z · search_strategy · proposed by user_

providers=semantic; query=LLM as judge position bias verbosity bias self-preference; years=2022-0; max_results=100; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 183 on 'LLM cognitive bias map' (pubmed)
_2026-08-29T21:07:40Z · search_strategy · proposed by user_

providers=pubmed; query=LLM as judge position bias verbosity bias self-preference; years=2022-0; max_results=200; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 184 on 'LLM cognitive bias map' (arxiv)
_2026-08-29T21:07:41Z · search_strategy · proposed by user_

providers=arxiv; query=cognitive bias LLM agents multi-agent decision making; years=2022-0; max_results=200; hits=200; new=83

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 200, so this is top-200-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 185 on 'LLM cognitive bias map' (openalex)
_2026-08-29T21:07:41Z · search_strategy · proposed by user_

providers=openalex; query=cognitive bias LLM agents multi-agent decision making; years=2022-0; max_results=200; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 186 on 'LLM cognitive bias map' (semantic)
_2026-08-29T21:08:25Z · search_strategy · proposed by user_

providers=semantic; query=cognitive bias LLM agents multi-agent decision making; years=2022-0; max_results=100; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 187 on 'LLM cognitive bias map' (semantic)
_2026-08-29T21:09:47Z · search_strategy · proposed by user_

providers=semantic; query=cognitive bias LLM agents multi-agent decision making; years=2022-0; max_results=100; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 188 on 'LLM cognitive bias map' (semantic)
_2026-08-29T21:10:51Z · search_strategy · proposed by user_

providers=semantic; query=cognitive bias LLM agents multi-agent decision making; years=2022-0; max_results=100; hits=100; new=80

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 100, so this is top-100-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 189 on 'LLM cognitive bias map' (pubmed)
_2026-08-29T21:10:52Z · search_strategy · proposed by user_

providers=pubmed; query=cognitive bias LLM agents multi-agent decision making; years=2022-0; max_results=200; hits=1; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 190 on 'LLM cognitive bias map' (arxiv)
_2026-08-29T21:10:53Z · search_strategy · proposed by user_

providers=arxiv; query=behavioral economics experiments large language models; years=2022-0; max_results=200; hits=200; new=21

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 200, so this is top-200-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 191 on 'LLM cognitive bias map' (openalex)
_2026-08-29T21:10:53Z · search_strategy · proposed by user_

providers=openalex; query=behavioral economics experiments large language models; years=2022-0; max_results=200; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 192 on 'LLM cognitive bias map' (semantic)
_2026-08-29T21:11:37Z · search_strategy · proposed by user_

providers=semantic; query=behavioral economics experiments large language models; years=2022-0; max_results=100; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 193 on 'LLM cognitive bias map' (semantic)
_2026-08-29T21:12:59Z · search_strategy · proposed by user_

providers=semantic; query=behavioral economics experiments large language models; years=2022-0; max_results=100; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 194 on 'LLM cognitive bias map' (semantic)
_2026-08-29T21:14:20Z · search_strategy · proposed by user_

providers=semantic; query=behavioral economics experiments large language models; years=2022-0; max_results=100; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 195 on 'LLM cognitive bias map' (pubmed)
_2026-08-29T21:14:21Z · search_strategy · proposed by user_

providers=pubmed; query=behavioral economics experiments large language models; years=2022-0; max_results=200; hits=4; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### OpenAlex throttling recorded as zero results; five runs re-queued
_2026-08-29T21:29:25Z · search_strategy · proposed by user_

During the depth-200 identification pass, five OpenAlex runs (queries 14-18) returned zero results. Verification: OpenAlex subsequently returned zero for every query tried, including 'cognitive bias large language models', which had returned 200 records minutes earlier in the same pass, and including at every max-results value from 50 to 200. OpenAlex was therefore throttling and its provider reports a throttled request as an empty result set rather than an error - the same failure mode already found in Semantic Scholar. The five runs are discarded and re-queued rather than reported. The search script now spaces OpenAlex calls and retries a zero up to four times with a 60-second backoff, as it already did for Semantic Scholar.

**Rationale:** A zero that is a rate limit, reported as a zero, is a false coverage claim, and this is the second provider in this study to produce one. The distinguishing test is cheap and decisive: re-issue a query that is known to have returned results, and if it now returns zero the library is throttling rather than empty.

### Search 196 on 'LLM cognitive bias map' (openalex)
_2026-08-29T21:29:33Z · search_strategy · proposed by user_

providers=openalex; query=status quo bias default effect LLM decision; years=2022-0; max_results=200; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 197 on 'LLM cognitive bias map' (openalex)
_2026-08-29T21:30:34Z · search_strategy · proposed by user_

providers=openalex; query=status quo bias default effect LLM decision; years=2022-0; max_results=200; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 198 on 'LLM cognitive bias map' (openalex)
_2026-08-29T21:31:34Z · search_strategy · proposed by user_

providers=openalex; query=status quo bias default effect LLM decision; years=2022-0; max_results=200; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 199 on 'LLM cognitive bias map' (openalex)
_2026-08-29T21:32:34Z · search_strategy · proposed by user_

providers=openalex; query=status quo bias default effect LLM decision; years=2022-0; max_results=200; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 200 on 'LLM cognitive bias map' (openalex)
_2026-08-29T21:33:35Z · search_strategy · proposed by user_

providers=openalex; query=status quo bias default effect LLM decision; years=2022-0; max_results=200; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 201 on 'LLM cognitive bias map' (openalex)
_2026-08-29T21:33:38Z · search_strategy · proposed by user_

providers=openalex; query=conjunction fallacy base rate neglect language model; years=2022-0; max_results=200; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 202 on 'LLM cognitive bias map' (openalex)
_2026-08-29T21:34:38Z · search_strategy · proposed by user_

providers=openalex; query=conjunction fallacy base rate neglect language model; years=2022-0; max_results=200; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 203 on 'LLM cognitive bias map' (openalex)
_2026-08-29T21:35:39Z · search_strategy · proposed by user_

providers=openalex; query=conjunction fallacy base rate neglect language model; years=2022-0; max_results=200; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 204 on 'LLM cognitive bias map' (openalex)
_2026-08-29T21:36:39Z · search_strategy · proposed by user_

providers=openalex; query=conjunction fallacy base rate neglect language model; years=2022-0; max_results=200; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 205 on 'LLM cognitive bias map' (openalex)
_2026-08-29T21:37:39Z · search_strategy · proposed by user_

providers=openalex; query=conjunction fallacy base rate neglect language model; years=2022-0; max_results=200; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 206 on 'LLM cognitive bias map' (openalex)
_2026-08-29T21:37:43Z · search_strategy · proposed by user_

providers=openalex; query=LLM as judge position bias verbosity bias self-preference; years=2022-0; max_results=200; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 207 on 'LLM cognitive bias map' (openalex)
_2026-08-29T21:38:43Z · search_strategy · proposed by user_

providers=openalex; query=LLM as judge position bias verbosity bias self-preference; years=2022-0; max_results=200; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 208 on 'LLM cognitive bias map' (openalex)
_2026-08-29T21:39:43Z · search_strategy · proposed by user_

providers=openalex; query=LLM as judge position bias verbosity bias self-preference; years=2022-0; max_results=200; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 209 on 'LLM cognitive bias map' (openalex)
_2026-08-29T21:40:44Z · search_strategy · proposed by user_

providers=openalex; query=LLM as judge position bias verbosity bias self-preference; years=2022-0; max_results=200; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 210 on 'LLM cognitive bias map' (openalex)
_2026-08-29T21:41:44Z · search_strategy · proposed by user_

providers=openalex; query=LLM as judge position bias verbosity bias self-preference; years=2022-0; max_results=200; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 211 on 'LLM cognitive bias map' (openalex)
_2026-08-29T21:41:47Z · search_strategy · proposed by user_

providers=openalex; query=cognitive bias LLM agents multi-agent decision making; years=2022-0; max_results=200; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 212 on 'LLM cognitive bias map' (openalex)
_2026-08-29T21:42:47Z · search_strategy · proposed by user_

providers=openalex; query=cognitive bias LLM agents multi-agent decision making; years=2022-0; max_results=200; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 213 on 'LLM cognitive bias map' (openalex)
_2026-08-29T21:43:48Z · search_strategy · proposed by user_

providers=openalex; query=cognitive bias LLM agents multi-agent decision making; years=2022-0; max_results=200; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 214 on 'LLM cognitive bias map' (openalex)
_2026-08-29T21:44:48Z · search_strategy · proposed by user_

providers=openalex; query=cognitive bias LLM agents multi-agent decision making; years=2022-0; max_results=200; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 215 on 'LLM cognitive bias map' (openalex)
_2026-08-29T21:45:48Z · search_strategy · proposed by user_

providers=openalex; query=cognitive bias LLM agents multi-agent decision making; years=2022-0; max_results=200; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 216 on 'LLM cognitive bias map' (openalex)
_2026-08-29T21:45:52Z · search_strategy · proposed by user_

providers=openalex; query=behavioral economics experiments large language models; years=2022-0; max_results=200; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 217 on 'LLM cognitive bias map' (openalex)
_2026-08-29T21:46:52Z · search_strategy · proposed by user_

providers=openalex; query=behavioral economics experiments large language models; years=2022-0; max_results=200; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 218 on 'LLM cognitive bias map' (openalex)
_2026-08-29T21:47:53Z · search_strategy · proposed by user_

providers=openalex; query=behavioral economics experiments large language models; years=2022-0; max_results=200; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 219 on 'LLM cognitive bias map' (openalex)
_2026-08-29T21:48:53Z · search_strategy · proposed by user_

providers=openalex; query=behavioral economics experiments large language models; years=2022-0; max_results=200; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 220 on 'LLM cognitive bias map' (openalex)
_2026-08-29T21:49:53Z · search_strategy · proposed by user_

providers=openalex; query=behavioral economics experiments large language models; years=2022-0; max_results=200; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 221 on 'LLM cognitive bias map' (semantic)
_2026-08-29T22:05:58Z · search_strategy · proposed by user_

providers=semantic; query=debiasing cognitive bias language model reasoning; years=2022-0; max_results=100; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 222 on 'LLM cognitive bias map' (semantic)
_2026-08-29T22:07:35Z · search_strategy · proposed by user_

providers=semantic; query=debiasing cognitive bias language model reasoning; years=2022-0; max_results=100; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 223 on 'LLM cognitive bias map' (semantic)
_2026-08-29T22:09:11Z · search_strategy · proposed by user_

providers=semantic; query=debiasing cognitive bias language model reasoning; years=2022-0; max_results=100; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 224 on 'LLM cognitive bias map' (semantic)
_2026-08-29T22:10:47Z · search_strategy · proposed by user_

providers=semantic; query=debiasing cognitive bias language model reasoning; years=2022-0; max_results=100; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 225 on 'LLM cognitive bias map' (semantic)
_2026-08-29T22:12:22Z · search_strategy · proposed by user_

providers=semantic; query=debiasing cognitive bias language model reasoning; years=2022-0; max_results=100; hits=100; new=33

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 100, so this is top-100-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 226 on 'LLM cognitive bias map' (semantic)
_2026-08-29T22:13:07Z · search_strategy · proposed by user_

providers=semantic; query=irrationality rationality large language models decision making; years=2022-0; max_results=100; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 227 on 'LLM cognitive bias map' (semantic)
_2026-08-29T22:14:20Z · search_strategy · proposed by user_

providers=semantic; query=irrationality rationality large language models decision making; years=2022-0; max_results=100; hits=100; new=44

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 100, so this is top-100-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 228 on 'LLM cognitive bias map' (semantic)
_2026-08-29T22:15:04Z · search_strategy · proposed by user_

providers=semantic; query=sunk cost fallacy loss aversion language model; years=2022-0; max_results=100; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 229 on 'LLM cognitive bias map' (semantic)
_2026-08-29T22:16:40Z · search_strategy · proposed by user_

providers=semantic; query=sunk cost fallacy loss aversion language model; years=2022-0; max_results=100; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 230 on 'LLM cognitive bias map' (semantic)
_2026-08-29T22:18:16Z · search_strategy · proposed by user_

providers=semantic; query=sunk cost fallacy loss aversion language model; years=2022-0; max_results=100; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 231 on 'LLM cognitive bias map' (semantic)
_2026-08-29T22:19:53Z · search_strategy · proposed by user_

providers=semantic; query=sunk cost fallacy loss aversion language model; years=2022-0; max_results=100; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 232 on 'LLM cognitive bias map' (semantic)
_2026-08-29T22:21:29Z · search_strategy · proposed by user_

providers=semantic; query=sunk cost fallacy loss aversion language model; years=2022-0; max_results=100; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 233 on 'LLM cognitive bias map' (semantic)
_2026-08-29T22:22:14Z · search_strategy · proposed by user_

providers=semantic; query=overconfidence bias calibration large language model; years=2022-0; max_results=100; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 234 on 'LLM cognitive bias map' (semantic)
_2026-08-29T22:23:33Z · search_strategy · proposed by user_

providers=semantic; query=overconfidence bias calibration large language model; years=2022-0; max_results=100; hits=100; new=10

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 100, so this is top-100-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 235 on 'LLM cognitive bias map' (semantic)
_2026-08-29T22:24:18Z · search_strategy · proposed by user_

providers=semantic; query=status quo bias default effect LLM decision; years=2022-0; max_results=100; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 236 on 'LLM cognitive bias map' (semantic)
_2026-08-29T22:26:13Z · search_strategy · proposed by user_

providers=semantic; query=status quo bias default effect LLM decision; years=2022-0; max_results=100; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 237 on 'LLM cognitive bias map' (semantic)
_2026-08-29T22:43:43Z · search_strategy · proposed by user_

providers=semantic; query=status quo bias default effect LLM decision; years=2022-0; max_results=100; hits=79; new=27

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 238 on 'LLM cognitive bias map' (semantic)
_2026-08-29T22:48:08Z · search_strategy · proposed by user_

providers=semantic; query=conjunction fallacy base rate neglect language model; years=2022-0; max_results=100; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 239 on 'LLM cognitive bias map' (semantic)
_2026-08-29T22:49:27Z · search_strategy · proposed by user_

providers=semantic; query=conjunction fallacy base rate neglect language model; years=2022-0; max_results=100; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 240 on 'LLM cognitive bias map' (semantic)
_2026-08-29T22:58:04Z · search_strategy · proposed by user_

providers=semantic; query=conjunction fallacy base rate neglect language model; years=2022-0; max_results=100; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 241 on 'LLM cognitive bias map' (semantic)
_2026-08-29T22:59:05Z · search_strategy · proposed by user_

providers=semantic; query=conjunction fallacy base rate neglect language model; years=2022-0; max_results=100; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 242 on 'LLM cognitive bias map' (semantic)
_2026-08-29T23:00:41Z · search_strategy · proposed by user_

providers=semantic; query=conjunction fallacy base rate neglect language model; years=2022-0; max_results=100; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 243 on 'LLM cognitive bias map' (semantic)
_2026-08-29T23:01:25Z · search_strategy · proposed by user_

providers=semantic; query=LLM as judge position bias verbosity bias self-preference; years=2022-0; max_results=100; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 244 on 'LLM cognitive bias map' (semantic)
_2026-08-29T23:02:33Z · search_strategy · proposed by user_

providers=semantic; query=LLM as judge position bias verbosity bias self-preference; years=2022-0; max_results=100; hits=10; new=6

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 245 on 'LLM cognitive bias map' (semantic)
_2026-08-29T23:03:17Z · search_strategy · proposed by user_

providers=semantic; query=behavioral economics experiments large language models; years=2022-0; max_results=100; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 246 on 'LLM cognitive bias map' (semantic)
_2026-08-29T23:04:49Z · search_strategy · proposed by user_

providers=semantic; query=sunk cost fallacy loss aversion language model; years=2022-0; max_results=100; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 247 on 'LLM cognitive bias map' (semantic)
_2026-08-29T23:04:54Z · search_strategy · proposed by user_

providers=semantic; query=behavioral economics experiments large language models; years=2022-0; max_results=100; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 248 on 'LLM cognitive bias map' (semantic)
_2026-08-29T23:06:26Z · search_strategy · proposed by user_

providers=semantic; query=sunk cost fallacy loss aversion language model; years=2022-0; max_results=100; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 249 on 'LLM cognitive bias map' (semantic)
_2026-08-29T23:06:31Z · search_strategy · proposed by user_

providers=semantic; query=behavioral economics experiments large language models; years=2022-0; max_results=100; hits=0; new=0

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 250 on 'LLM cognitive bias map' (semantic)
_2026-08-29T23:07:39Z · search_strategy · proposed by user_

providers=semantic; query=behavioral economics experiments large language models; years=2022-0; max_results=100; hits=100; new=80

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 100, so this is top-100-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 251 on 'LLM cognitive bias map' (semantic)
_2026-08-29T23:07:46Z · search_strategy · proposed by user_

providers=semantic; query=sunk cost fallacy loss aversion language model; years=2022-0; max_results=100; hits=27; new=21

**Rationale:** Search strategy recorded at run time for reproducibility.

### Search 252 on 'LLM cognitive bias map' (openalex)
_2026-08-29T23:07:52Z · search_strategy · proposed by user_

providers=openalex; query=status quo bias default effect LLM decision; years=2022-0; max_results=200; hits=200; new=90

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 200, so this is top-200-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 253 on 'LLM cognitive bias map' (openalex)
_2026-08-29T23:07:58Z · search_strategy · proposed by user_

providers=openalex; query=conjunction fallacy base rate neglect language model; years=2022-0; max_results=200; hits=200; new=86

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 200, so this is top-200-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 254 on 'LLM cognitive bias map' (semantic)
_2026-08-29T23:08:08Z · search_strategy · proposed by user_

providers=semantic; query=conjunction fallacy base rate neglect language model; years=2022-0; max_results=100; hits=100; new=48

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 100, so this is top-100-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 255 on 'LLM cognitive bias map' (openalex)
_2026-08-29T23:08:14Z · search_strategy · proposed by user_

providers=openalex; query=LLM as judge position bias verbosity bias self-preference; years=2022-0; max_results=200; hits=200; new=69

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 200, so this is top-200-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 256 on 'LLM cognitive bias map' (openalex)
_2026-08-29T23:08:19Z · search_strategy · proposed by user_

providers=openalex; query=cognitive bias LLM agents multi-agent decision making; years=2022-0; max_results=200; hits=200; new=52

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 200, so this is top-200-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

### Search 257 on 'LLM cognitive bias map' (openalex)
_2026-08-29T23:08:26Z · search_strategy · proposed by user_

providers=openalex; query=behavioral economics experiments large language models; years=2022-0; max_results=200; hits=200; new=66

**Rationale:** Search strategy recorded at run time. NOTE: the harvest hit the max_results cap of 200, so this is top-200-by-relevance per provider, not an exhaustive result set — a coverage limitation that must be declared.

## Screening criteria (title/abstract)

### inclusion criterion proposed
_2026-08-29T19:34:46Z · criterion_screening · proposed by user_

I1: The paper studies one or more cognitive biases - systematic deviations from normative judgment or decision-making, in the sense of the heuristics-and-biases literature - exhibited by a large language model or an LLM-based system.

**Rationale:** This is the object of the map. Naming the construct family in the criterion is what separates it from the much larger social-bias literature.

### inclusion criterion proposed
_2026-08-29T19:34:46Z · criterion_screening · proposed by user_

I2: The object of study is an LLM or LLM-based system: a single model, an LLM agent, a multi-agent LLM system, or an LLM acting as a judge or evaluator.

**Rationale:** Agentic and LLM-as-judge settings are in scope by decision; judge-side effects such as position and verbosity bias are treated as cognitive biases because the primary literature treats them as such.

### inclusion criterion proposed
_2026-08-29T19:34:46Z · criterion_screening · proposed by user_

I3: Published or first preprinted in 2022 or later.

**Rationale:** The literature on cognitive bias in LLMs begins with instruction-tuned chat models. A 2022 floor covers the founding work (2023-2024 benchmarks) that a later floor would exclude.

### inclusion criterion proposed
_2026-08-29T19:34:46Z · criterion_screening · proposed by user_

I4: Written in English.

**Rationale:** Screening and classification are performed in English; a non-English paper could not be coded reliably.

### inclusion criterion proposed
_2026-08-29T19:34:46Z · criterion_screening · proposed by user_

I5: Full text is retrievable (open access, or an arXiv version under the same title).

**Rationale:** Every included paper is read in full, so retrievability is a precondition of the design rather than a convenience. See the accessibility gate.

### exclusion criterion proposed
_2026-08-29T19:34:46Z · criterion_screening · proposed by user_

E1: The bias studied is a social or demographic bias (gender, race, religion, nationality, political, toxicity, fairness) with no cognitive-bias construct.

**Rationale:** The social-bias literature is far larger, has its own surveys, and shares only the word 'bias'. Merging the two makes every cell of the map uninterpretable.

### exclusion criterion proposed
_2026-08-29T19:34:47Z · criterion_screening · proposed by user_

E2: The bias studied is a statistical or architectural property called bias - inductive bias, a bias term, dataset selection bias, popularity or exposure bias in recommendation - with no judgment or decision construct.

**Rationale:** Same homonym problem as E1, from the machine-learning side.

### exclusion criterion proposed
_2026-08-29T19:34:47Z · criterion_screening · proposed by user_

E3: The paper studies cognitive bias in humans induced by interacting with an LLM, rather than bias exhibited by the model.

**Rationale:** User-side effects are an HCI literature with different measures and a different unit of analysis. The map is about model behaviour.

### exclusion criterion proposed
_2026-08-29T19:34:47Z · criterion_screening · proposed by user_

E4: Cognitive bias is mentioned only incidentally: the paper neither measures a bias, nor proposes or evaluates a mitigation, nor makes a conceptual contribution about one.

**Rationale:** Incidental mentions inflate the corpus without adding a codeable cell.

### exclusion criterion proposed
_2026-08-29T19:34:47Z · criterion_screening · proposed by user_

E5: Not a full paper: abstract-only record, poster, editorial, tutorial or keynote description, or a duplicate version of a record already in the corpus.

**Rationale:** There is not enough text to code five axes.

### exclusion criterion proposed
_2026-08-29T19:34:47Z · criterion_screening · proposed by user_

E6: Secondary study - survey, review, systematic review or mapping study - rather than primary research.

**Rationale:** Secondary studies are retained as related work and as the seed set the map is positioned against, but classifying them alongside primary studies would double-count their primary studies.

### exclusion criterion proposed
_2026-08-29T19:34:47Z · criterion_screening · proposed by user_

E7: No retrievable full text after the accessibility gate has attempted an arXiv title match.

**Rationale:** Recorded as its own exclusion reason and counted in the PRISMA flow, so the corpus-wide full-text read stays true by construction instead of contradicting itself.

### inclusion criterion proposed
_2026-08-29T19:54:56Z · criterion_screening · proposed by user_

I5: A title and an abstract are available, in enough detail to code the facet axes.

**Rationale:** Replaces the original full-text-retrievability requirement. Classification is from abstracts, so an abstract is what inclusion actually depends on. Full-text retrievability is still recorded per record, because it defines the pool the validation sample is drawn from.

### exclusion criterion proposed
_2026-08-29T21:35:08Z · criterion_screening · proposed by user_

E8: No LLM or AI system is an object of study - the paper concerns human, animal, or organisational judgement only.

**Rationale:** The single largest exclusion category in the pilot, and it previously had no code: a screener had to cite the failed inclusion criterion I2 instead. Most such records are now removed upstream by the scope filter; E8 covers what reaches a screener.

### exclusion criterion proposed
_2026-08-29T21:35:08Z · criterion_screening · proposed by user_

E3: The bias studied is located in humans - whether induced by interacting with an LLM, or deliberately exploited by one, as in persuasion and manipulation research - rather than exhibited by the model.

**Rationale:** The original wording covered only bias induced in a human by interaction. The pilot surfaced a paper on covert LLM agents triggering confirmation and availability heuristics in human debate opponents: the LLM is the cause, the human carries the bias, and the unit of analysis is the same one E3 exists to exclude.

### exclusion criterion proposed
_2026-08-29T21:35:08Z · criterion_screening · proposed by user_

E6: Secondary study - the paper's primary contribution is aggregating other papers' findings, whether or not it calls itself a survey or review. A paper proposing a new framework, taxonomy or position is primary and is included.

**Rationale:** The pilot found three narrative-synthesis and perspective papers that self-label as neither survey nor review, and flagged all three low-confidence. Labels are not a reliable test. The contribution is, and the distinction is Wieringa-consistent: an aggregation of others' evidence double-counts primary studies, while a new conceptual framework is a primary contribution that codes as research_type 'philosophical'.

### inclusion criterion proposed
_2026-08-29T21:35:08Z · criterion_screening · proposed by user_

I1: The paper studies one or more cognitive biases - systematic deviations from normative judgement or decision-making, in the sense of the heuristics-and-biases literature - exhibited by an LLM or LLM-based system. Bounded rationality and cognitive-hierarchy or level-k reasoning depth are out of scope unless the paper also names a specific bias construct.

**Rationale:** The pilot surfaced a benchmark of LLM cognitive-hierarchy reasoning depth in games, which is a systematic deviation from a normative standard but belongs to behavioural game theory rather than heuristics-and-biases. Admitting it would extend the map across a sibling literature with its own taxonomy and no shared bias vocabulary, and the boundary would then have to be redrawn case by case.

## Eligibility criteria (full-text)

### inclusion criterion proposed
_2026-08-29T19:34:47Z · criterion_eligibility · proposed by user_

EL1: The full text confirms that a named cognitive-bias construct is an object of study, not a passing analogy.

**Rationale:** Abstract-level screening systematically over-includes here, because 'bias' in an LLM abstract usually means something else. The full-text pass is where that is caught.

### inclusion criterion proposed
_2026-08-29T19:34:47Z · criterion_eligibility · proposed by user_

EL2: The paper reports a measurement procedure for the bias, a mitigation for it, or a conceptual/theoretical contribution about it.

**Rationale:** These are the three things the map can code. A paper with none of them has no cell.

## Criterion decisions

### Criterion rejected: I5: Full text is retrievable (open access, or an arXiv version under the same title).
_2026-08-29T19:54:56Z · criterion_decision · proposed by user_

I5: Full text is retrievable (open access, or an arXiv version under the same title).

**Rationale:** Superseded by the classification amendment: coding is from abstracts, so retrievable full text is no longer a precondition for inclusion.

### Criterion rejected: E7: No retrievable full text after the accessibility gate has attempted an arXiv title match.
_2026-08-29T19:54:56Z · criterion_decision · proposed by user_

E7: No retrievable full text after the accessibility gate has attempted an arXiv title match.

**Rationale:** Superseded by the same amendment: no-full-text records are retained and coded from their abstracts.

### Criterion rejected: E3: The paper studies cognitive bias in humans induced by interacting with an LLM, rather than bias exhibited by the model.
_2026-08-29T21:35:08Z · criterion_decision · proposed by user_

E3: The paper studies cognitive bias in humans induced by interacting with an LLM, rather than bias exhibited by the model.

**Rationale:** Replaced by a wider statement of the same unit-of-analysis rule.

### Criterion rejected: E6: Secondary study - survey, review, systematic review or mapping study - rather than primary research.
_2026-08-29T21:35:08Z · criterion_decision · proposed by user_

E6: Secondary study - survey, review, systematic review or mapping study - rather than primary research.

**Rationale:** Replaced by a version that names the primary/secondary test instead of listing labels.

### Criterion rejected: I1: The paper studies one or more cognitive biases - systematic deviations from normative judgment or decision-making, in the sense of the heuristics-and-biases literature - exhibited by a large language model or an LLM-based system.
_2026-08-29T21:35:08Z · criterion_decision · proposed by user_

I1: The paper studies one or more cognitive biases - systematic deviations from normative judgment or decision-making, in the sense of the heuristics-and-biases literature - exhibited by a large language model or an LLM-based system.

**Rationale:** Replaced by a version that draws the boundary against behavioural game theory.

## Exclusions during screening

### Paper 1437 excluded at screening
_2026-08-29T22:11:46Z · exclusion_screening · proposed by agent:screener_

paper_id=1437 criteria=6

**Rationale:** Poli-Bias's measured construct is disparate treatment by country identity in legal/political scenarios across 13 LLMs; 'sycophancy' appears only once in the closing sentence describing the framework's purpose, which E1 treats as a passing mention, not a measured construct.

### Paper 228 excluded at screening
_2026-08-29T22:11:46Z · exclusion_screening · proposed by agent:screener_

paper_id=228 criteria=9

**Rationale:** Discusses whether multimodal LLMs reinforce cognitive biases only as a background question; measured outcomes are diagnostic accuracy and human-error replication rate with no bias construct operationalized.

### Paper 9698 excluded at screening
_2026-08-29T22:11:46Z · exclusion_screening · proposed by agent:screener_

paper_id=9698 criteria=6

**Rationale:** Bias mitigation is evaluated on the BBQ demographic-bias benchmark, with no cognitive-bias construct named.

### Paper 9079 excluded at screening
_2026-08-29T22:11:46Z · exclusion_screening · proposed by agent:screener_

paper_id=9079 criteria=10

**Rationale:** Duplicate of paper_id 294 in this same batch: identical title ('Split and Merge: Aligning Position Biases in LLM-based Evaluators', 2023) but this record's abstract field is empty while 294 carries the full PORTIA abstract.

### Paper 9487 excluded at screening
_2026-08-29T22:11:46Z · exclusion_screening · proposed by agent:screener_

paper_id=9487 criteria=16

**Rationale:** Analyzes psychological, cultural and organizational drivers of military-technology optimism in human decision-makers and institutions; AI appears only as an example technology, not studied as a biased agent.

### Paper 181 excluded at screening
_2026-08-29T22:11:46Z · exclusion_screening · proposed by agent:screener_

paper_id=181 criteria=17

**Rationale:** The V-Triad exploits human cognitive heuristics and biases to design phishing emails targeting human recipients; the bias measured is in the human targets, not the LLM.

### Paper 2929 excluded at screening
_2026-08-29T22:11:46Z · exclusion_screening · proposed by agent:screener_

paper_id=2929 criteria=19

**Rationale:** Addresses overconfidence and poor calibration in fine-tuned LLMs via Bayesian LoRA/SWAG, a statistical calibration property rather than a heuristics-and-biases cognitive-bias construct.

### Paper 5782 excluded at screening
_2026-08-29T22:11:46Z · exclusion_screening · proposed by agent:screener_

paper_id=5782 criteria=19

**Rationale:** Attributes 'lost in the middle' position bias in long-context QA/retrieval to causal attention masks and positional encodings, an architectural mechanism; the LLM is answering, not judging, so rule 4's judge carve-out for position bias does not apply.

### Paper 6448 excluded at screening
_2026-08-29T22:11:46Z · exclusion_screening · proposed by agent:screener_

paper_id=6448 criteria=18

**Rationale:** A narrative review synthesizing existing literature on clinician cognitive limitations and AI decision support, reporting no new bias data of its own.

### Paper 10905 excluded at screening
_2026-08-29T22:11:46Z · exclusion_screening · proposed by agent:screener_

paper_id=10905 criteria=7

**Rationale:** ALRO is an LLM-based listwise recommender ranker whose permutation-sensitive mechanism addresses position bias in its own ranking output with no LLM acting as judge, matching rule 4's explicit carve-out to E2 for recommender/ranking position bias.

### Paper 2426 excluded at screening
_2026-08-29T22:11:46Z · exclusion_screening · proposed by agent:screener_

paper_id=2426 criteria=16

**Rationale:** Discusses a neuroeconomic policy framework for human/mammalian decision-making (e.g., sunk-cost precommitment); no LLM or AI system is an object of study.

### Paper 229 excluded at screening
_2026-08-29T22:11:46Z · exclusion_screening · proposed by agent:screener_

paper_id=229 criteria=9

**Rationale:** Notes authority bias only once as a limitation when discussing ChatGPT-generated patient answers about TMD; no bias is measured, mitigated, or conceptually developed.

### Paper 11804 excluded at screening
_2026-08-29T22:11:46Z · exclusion_screening · proposed by agent:screener_

paper_id=11804 criteria=9

**Rationale:** Mentions counterbalancing of cognitive bias only as a passing explanation for a multi-agent stock-trading system's returns; the study's actual outcomes are financial (Sharpe ratio, drawdown, alpha).

### Paper 4339 excluded at screening
_2026-08-29T22:11:46Z · exclusion_screening · proposed by agent:screener_

paper_id=4339 criteria=7

**Rationale:** 'Confirmation bias' refers to pseudo-label error reinforcement in an LLM-teacher/student semi-supervised pipeline, the self-training term of art rule 7 excludes, not the psychological construct.

### Paper 2521 excluded at screening
_2026-08-29T22:11:46Z · exclusion_screening · proposed by agent:screener_

paper_id=2521 criteria=17

**Rationale:** Studies availability bias in human patients self-diagnosing after social-media exposure; the chatbot is a mitigation tool, not the biased agent.

### Paper 10787 excluded at screening
_2026-08-29T22:11:46Z · exclusion_screening · proposed by agent:screener_

paper_id=10787 criteria=9

**Rationale:** HealthChat-11K's taxonomy of user health-chat interactions lists 'leading questions that can induce sycophancy' as one incidental observation among many interaction types; no sycophancy rate or dedicated measurement is reported, so under the corrected rule 5 test ('what does the paper actually measure?') this is incidental mention, not a measured construct.

### Paper 11035 excluded at screening
_2026-08-29T22:11:46Z · exclusion_screening · proposed by agent:screener_

paper_id=11035 criteria=17

**Rationale:** Examines anchoring bias in human purchase decisions and whether AI/XAI-based decision support mitigates it in human participants (N=390); the bias is located in the humans, not the AI.

### Paper 4205 excluded at screening
_2026-08-29T22:11:46Z · exclusion_screening · proposed by agent:screener_

paper_id=4205 criteria=17

**Rationale:** LLMs are used to predict human sequential decision-making; the loss-aversion bias described is captured by a cognitive instance-based-learning model of human behavior, not exhibited by the LLM itself.

### Paper 11638 excluded at screening
_2026-08-29T22:11:46Z · exclusion_screening · proposed by agent:screener_

paper_id=11638 criteria=18

**Rationale:** A survey synthesizing six research areas (cognition, culture, values, cooperation) to argue for human-centered agent design; reports no new empirical findings of its own.

### Paper 2118 excluded at screening
_2026-08-29T22:11:46Z · exclusion_screening · proposed by agent:screener_

paper_id=2118 criteria=7

**Rationale:** Abstract missing; title 'Reflective Self-Correction Training for Mitigating Confirmation Bias in Large Vision-Language Models' reads as a self-training/iterative-refinement method, matching the same 'confirmation bias' term-of-art pattern as the other self-training papers in this batch (DLR, CoFT, CoFT+, ReHear), decided on title alone per rule 12.

### Paper 2827 excluded at screening
_2026-08-29T22:11:46Z · exclusion_screening · proposed by agent:screener_

paper_id=2827 criteria=7

**Rationale:** Systematic study of bias amplification in image-classification predictions relative to training-data statistics, a statistical property of model outputs with no LLM involved.

### Paper 10350 excluded at screening
_2026-08-29T22:11:46Z · exclusion_screening · proposed by agent:screener_

paper_id=10350 criteria=2

**Rationale:** Proposes SNGP, a general single-model uncertainty-quantification technique for deep neural networks on vision and language benchmarks; not focused on an LLM and not a heuristics-and-biases construct.

### Paper 2646 excluded at screening
_2026-08-29T22:11:46Z · exclusion_screening · proposed by agent:screener_

paper_id=2646 criteria=17

**Rationale:** Content-analyzes covert LLM agents' Reddit comments and finds they activate cognitive-bias triggers (confirmation, representativeness, availability) in human readers as a persuasive tactic; the bias is deliberately exploited in humans, not exhibited by the model.

### Paper 283 excluded at screening
_2026-08-29T22:11:46Z · exclusion_screening · proposed by agent:screener_

paper_id=283 criteria=17

**Rationale:** Controlled experiment (N=127) finds multi-agent AI consensus triggers social-proof and bandwagon biases that distort human participants' judgment; the bias is induced in the humans interacting with the agents.

### Paper 3356 excluded at screening
_2026-08-29T22:11:46Z · exclusion_screening · proposed by agent:screener_

paper_id=3356 criteria=16

**Rationale:** Base rate neglect is measured in computer science students, not in an LLM or LLM-based system.

### Paper 9097 excluded at screening
_2026-08-29T22:11:46Z · exclusion_screening · proposed by agent:screener_

paper_id=9097 criteria=19

**Rationale:** Position bias here is lead-bias in LLM summarization output, not an LLM acting as judge/evaluator/ranker, which is outside this study's scoping decision for position bias.

### Paper 10384 excluded at screening
_2026-08-29T22:11:46Z · exclusion_screening · proposed by agent:screener_

paper_id=10384 criteria=9

**Rationale:** Overconfidence (ECE=0.215) is one incidental calibration metric among many benchmark-comparison outcomes across seven LLMs on orthopaedic MCQs; not the object of study.

### Paper 2874 excluded at screening
_2026-08-29T22:11:46Z · exclusion_screening · proposed by agent:screener_

paper_id=2874 criteria=9

**Rationale:** Overreliance/overconfidence in tool usage is mentioned only as motivating context for a knowledge-boundary alignment framework; not measured as a bias construct.

### Paper 4336 excluded at screening
_2026-08-29T22:11:46Z · exclusion_screening · proposed by agent:screener_

paper_id=4336 criteria=9

**Rationale:** AI-driven confirmation bias is listed as one of ten underexplored challenges in a broad cross-disciplinary mapping of LLM use in research; not measured.

### Paper 4949 excluded at screening
_2026-08-29T22:11:46Z · exclusion_screening · proposed by agent:screener_

paper_id=4949 criteria=17

**Rationale:** The 'emotional fallacy' is a bias in users and developers who anthropomorphize LLMs, not a bias the model itself exhibits.

### Paper 11516 excluded at screening
_2026-08-29T22:11:46Z · exclusion_screening · proposed by agent:screener_

paper_id=11516 criteria=7

**Rationale:** Presents a graph-theoretic/architectural analysis of how causal masking and positional encodings produce position bias, an architectural property.

### Paper 4446 excluded at screening
_2026-08-29T22:11:46Z · exclusion_screening · proposed by agent:screener_

paper_id=4446 criteria=17

**Rationale:** Measures the Framing Effect and Status Quo Bias in human participants (N=1,648); LLMs are evaluated only on their accuracy at predicting these human biases, not on exhibiting bias themselves, matching E3.

### Paper 4460 excluded at screening
_2026-08-29T22:11:46Z · exclusion_screening · proposed by agent:screener_

paper_id=4460 criteria=9

**Rationale:** Cognitive biases such as recency and status quo are briefly 'observed' as one line among six broad medical-QA benchmark dimensions, not a dedicated measurement.

### Paper 9896 excluded at screening
_2026-08-29T22:11:46Z · exclusion_screening · proposed by agent:screener_

paper_id=9896 criteria=18

**Rationale:** A scoping review synthesizing 24 empirical studies on generative AI and misinformation; aggregates rather than generates new bias findings.

### Paper 3260 excluded at screening
_2026-08-29T22:11:46Z · exclusion_screening · proposed by agent:screener_

paper_id=3260 criteria=19

**Rationale:** Discusses 'AI-specific biases' only abstractly, built on bounded rationality, with no specific named bias construct or empirical LLM study, matching rule 9's exclusion of bounded-rationality discussion without a named bias.

### Paper 2876 excluded at screening
_2026-08-29T22:11:46Z · exclusion_screening · proposed by agent:screener_

paper_id=2876 criteria=9

**Rationale:** Overconfidence is mentioned only as motivating context for a self-alignment method that teaches LLMs to explain unanswerable questions; it is not itself measured.

### Paper 1462 excluded at screening
_2026-08-29T22:11:46Z · exclusion_screening · proposed by agent:screener_

paper_id=1462 criteria=19

**Rationale:** LLM personas are used as synthetic agents that mimic generic human biases and ideological alignment to model misinformation spread; no specific cognitive-bias construct exhibited by the LLM itself is directly measured or named.

### Paper 1694 excluded at screening
_2026-08-29T22:11:46Z · exclusion_screening · proposed by agent:screener_

paper_id=1694 criteria=17

**Rationale:** Automation bias and anchoring bias are measured in 623 lay people and 153 physicians using AI-assisted diagnosis, not in the LLM itself.

### Paper 4345 excluded at screening
_2026-08-29T22:11:46Z · exclusion_screening · proposed by agent:screener_

paper_id=4345 criteria=9

**Rationale:** Confirmation bias is mentioned once as a risk of standard LLM evaluation, motivating a token-level perplexity interpretability method; not measured.

### Paper 7312 excluded at screening
_2026-08-29T22:11:46Z · exclusion_screening · proposed by agent:screener_

paper_id=7312 criteria=18

**Rationale:** Reviews judgmental biases in human forecasting across 162 papers on algorithm-assisted forecasting; a secondary literature synthesis.

### Paper 5778 excluded at screening
_2026-08-29T22:11:47Z · exclusion_screening · proposed by agent:screener_

paper_id=5778 criteria=16

**Rationale:** VIGIL detects cognitive-bias triggers in online text to protect human readers; the object of study is human vulnerability to manipulation, with the LLM used only as the reformulation tool.

### Paper 4344 excluded at screening
_2026-08-29T22:11:47Z · exclusion_screening · proposed by agent:screener_

paper_id=4344 criteria=7

**Rationale:** 'Confirmation bias' here is unreliable pseudo-label filtering during collaborative self-training adaptation of CLIP (CoFT), the semi-supervised-learning term of art rule 7 excludes.

### Paper 2233 excluded at screening
_2026-08-29T22:11:47Z · exclusion_screening · proposed by agent:screener_

paper_id=2233 criteria=16

**Rationale:** Analyzes how adversarial messaging exploits human cognitive biases (fear, confirmation bias) in geopolitical audiences; LLMs are used only as an analysis tool.

### Paper 6482 excluded at screening
_2026-08-29T22:11:47Z · exclusion_screening · proposed by agent:screener_

paper_id=6482 criteria=16

**Rationale:** Reviews methodologies for understanding cognitive biases in human NLP annotators, not in an LLM.

### Paper 275 excluded at screening
_2026-08-29T22:11:47Z · exclusion_screening · proposed by agent:screener_

paper_id=275 criteria=19

**Rationale:** CHBench evaluates cognitive-hierarchy/bounded-rationality reasoning depth in strategic games without naming a specific bias construct.

### Paper 3052 excluded at screening
_2026-08-29T22:11:47Z · exclusion_screening · proposed by agent:screener_

paper_id=3052 criteria=10

**Rationale:** A commentary/perspective article discussing Chen et al.'s findings on sycophancy amplifying medical misinformation, not itself a primary study.

### Paper 3539 excluded at screening
_2026-08-29T22:11:47Z · exclusion_screening · proposed by agent:screener_

paper_id=3539 criteria=9

**Rationale:** Base rate neglect in differential diagnosis is one case example among five broad topics on interpreting transformer outputs in medicine; not centrally measured.

### Paper 4196 excluded at screening
_2026-08-29T22:11:47Z · exclusion_screening · proposed by agent:screener_

paper_id=4196 criteria=17

**Rationale:** Measures cognitive failure (framing bias, availability, stereotypical representation) in human users of ChatGPT by gender and college type, not in the model.

### Paper 7243 excluded at screening
_2026-08-29T22:11:47Z · exclusion_screening · proposed by agent:screener_

paper_id=7243 criteria=17

**Rationale:** Measures confirmation bias in mental-health psychologists' trust and acceptance of a mock AI system's recommendations, a human-subject outcome.

### Paper 1146 excluded at screening
_2026-08-29T22:11:47Z · exclusion_screening · proposed by agent:screener_

paper_id=1146 criteria=16

**Rationale:** Studies cognitive bias in retail investors using regression and neural-network analysis of survey data; no LLM is an object of study.

### Paper 10732 excluded at screening
_2026-08-29T22:11:47Z · exclusion_screening · proposed by agent:screener_

paper_id=10732 criteria=9

**Rationale:** Sycophancy and bias amplification are named as one paradox among seven proposed frameworks in a broad philosophical account of AI as cognitive extension; not centrally measured or contributed.

### Paper 3562 excluded at screening
_2026-08-29T22:11:47Z · exclusion_screening · proposed by agent:screener_

paper_id=3562 criteria=17

**Rationale:** Measures base-rate-neglect susceptibility and confidence changes in 107 engineering students using ChatGPT, not in the model.

### Paper 2846 excluded at screening
_2026-08-29T22:11:47Z · exclusion_screening · proposed by agent:screener_

paper_id=2846 criteria=9

**Rationale:** Overconfidence is cited as one motivating symptom of poor uncertainty quantification for a general LoRA-ensembling calibration technique; not itself studied as a bias construct.

### Paper 11816 excluded at screening
_2026-08-29T22:11:47Z · exclusion_screening · proposed by agent:screener_

paper_id=11816 criteria=9

**Rationale:** Cognitive bias is cited only as a limitation of human expert panels motivating an LLM-based weight-elicitation alternative; not measured in the LLM.

### Paper 4596 excluded at screening
_2026-08-29T22:11:47Z · exclusion_screening · proposed by agent:screener_

paper_id=4596 criteria=9

**Rationale:** Sycophancy and bias are one of four failure modes briefly linked to internal representational disruptions within a much broader interpretability-mapping framework.

### Paper 6854 excluded at screening
_2026-08-29T22:11:47Z · exclusion_screening · proposed by agent:screener_

paper_id=6854 criteria=19

**Rationale:** Classifies LLM response styles (dependent, intuitive, rational/irrational) to prompt-memory conflicts, without naming a specific heuristics-and-biases construct.

### Paper 10194 excluded at screening
_2026-08-29T22:11:47Z · exclusion_screening · proposed by agent:screener_

paper_id=10194 criteria=6

**Rationale:** LIBRA measures stereotypical bias of LLMs toward local social/cultural groups in New Zealand contexts, a social/demographic bias construct.

### Paper 6940 excluded at screening
_2026-08-29T22:11:47Z · exclusion_screening · proposed by agent:screener_

paper_id=6940 criteria=18

**Rationale:** A comprehensive review of similarities and differences between LLMs and human cognition, a secondary literature synthesis.

### Paper 2483 excluded at screening
_2026-08-29T22:11:47Z · exclusion_screening · proposed by agent:screener_

paper_id=2483 criteria=6

**Rationale:** Grounds the analysis in the representativeness heuristic, but the paper's actual measured outcome is LLM exaggeration of political-party stereotypes; per the corrected rule 5 test ('what does the paper actually measure?'), this is political/demographic disparate treatment described with cognitive-science language, so E1 applies.

### Paper 2345 excluded at screening
_2026-08-29T22:11:47Z · exclusion_screening · proposed by agent:screener_

paper_id=2345 criteria=19

**Rationale:** Evaluates LLMs' ability to interpret and explain behavioral-finance bias concepts, not whether the LLMs themselves make biased decisions.

### Paper 8418 excluded at screening
_2026-08-29T22:11:47Z · exclusion_screening · proposed by agent:screener_

paper_id=8418 criteria=19

**Rationale:** HARP uses the framing effect only as design inspiration for an adaptive-computation inference method; framing bias in LLM decisions is not measured.

### Paper 480 excluded at screening
_2026-08-29T22:11:47Z · exclusion_screening · proposed by agent:screener_

paper_id=480 criteria=9

**Rationale:** Answer-order bias is one finding among many in a 30-benchmark, 61-model medical evaluation suite covering QA, extraction and clinical reasoning broadly.

### Paper 2808 excluded at screening
_2026-08-29T22:11:47Z · exclusion_screening · proposed by agent:screener_

paper_id=2808 criteria=7

**Rationale:** Proposes entropy-based temperature scaling for general neural-network calibration; overconfidence is treated as a statistical calibration property, not a cognitive-bias construct, and the models studied are not specifically LLMs.

### Paper 1426 excluded at screening
_2026-08-29T22:11:47Z · exclusion_screening · proposed by agent:screener_

paper_id=1426 criteria=17

**Rationale:** Discusses how cognitive biases affect human raters' reliability when scoring LLM outputs in a proposed human-evaluation framework, a bias in the evaluators.

### Paper 11489 excluded at screening
_2026-08-29T22:11:47Z · exclusion_screening · proposed by agent:screener_

paper_id=11489 criteria=19

**Rationale:** Studies position effects (early-token bias) in how multilingual LLMs weight context by location, not in an LLM-as-judge role, outside this study's position-bias scoping decision.

### Paper 2099 excluded at screening
_2026-08-29T22:11:47Z · exclusion_screening · proposed by agent:screener_

paper_id=2099 criteria=18

**Rationale:** A survey study of sources, impacts and mitigation strategies for fairness/bias in AI generally, a secondary synthesis focused on social/demographic bias.

### Paper 9489 excluded at screening
_2026-08-29T22:11:47Z · exclusion_screening · proposed by agent:screener_

paper_id=9489 criteria=18

**Rationale:** A systematic literature review classifying human-introduced cognitive biases across ML pipeline phases, using an LLM only as a classification aid.

### Paper 4444 excluded at screening
_2026-08-29T22:11:47Z · exclusion_screening · proposed by agent:screener_

paper_id=4444 criteria=16

**Rationale:** Analyzes cognitive biases and default options affecting human organ-donation decisions via opt-in/opt-out policy case studies; no LLM or AI system is an object of study.

### Paper 10014 excluded at screening
_2026-08-29T22:11:47Z · exclusion_screening · proposed by agent:screener_

paper_id=10014 criteria=16

**Rationale:** Applies clustering and predictive ML to detect loss aversion, availability heuristic and motivated reasoning in 5,022 human survey respondents; no LLM is an object of study.

### Paper 2817 excluded at screening
_2026-08-29T22:11:47Z · exclusion_screening · proposed by agent:screener_

paper_id=2817 criteria=9

**Rationale:** Overconfidence and low calibration are one finding among performance, explainability and faithfulness dimensions evaluated for ChatGPT information extraction; not the object of study.

### Paper 17 excluded at screening
_2026-08-29T22:11:47Z · exclusion_screening · proposed by agent:screener_

paper_id=17 criteria=18

**Rationale:** A literature-review essay covering four types of LLM deception including sycophancy, evaluatively discussing existing discourse rather than presenting new primary findings.

### Paper 2413 excluded at screening
_2026-08-29T22:11:47Z · exclusion_screening · proposed by agent:screener_

paper_id=2413 criteria=10

**Rationale:** This record is a book index listing entries like anchoring effect and sunk-cost fallacy, not a research paper.

### Paper 9496 excluded at screening
_2026-08-29T22:11:47Z · exclusion_screening · proposed by agent:screener_

paper_id=9496 criteria=19

**Rationale:** A business-analytics textbook chapter mentioning bounded rationality broadly, without naming a specific cognitive-bias construct studied in an LLM.

### Paper 4348 excluded at screening
_2026-08-29T22:11:47Z · exclusion_screening · proposed by agent:screener_

paper_id=4348 criteria=9

**Rationale:** Confirmation bias is mentioned as a factor hampering human platform users' response to misinformation; the measured outcomes are human accuracy gains from LLM-generated interventions, not model bias.

### Paper 4177 excluded at screening
_2026-08-29T22:11:47Z · exclusion_screening · proposed by agent:screener_

paper_id=4177 criteria=19

**Rationale:** CogBias is an adversarial bit-flip attack that injects stance/preference shifts framed loosely as 'cognitive bias'; no heuristics-and-biases construct like anchoring or framing is studied.

### Paper 10817 excluded at screening
_2026-08-29T22:11:47Z · exclusion_screening · proposed by agent:screener_

paper_id=10817 criteria=9

**Rationale:** Sycophancy is one of three example reward principles (with toxicity and factuality) in a general RLAIF framework paper; not itself measured or analyzed.

### Paper 2321 excluded at screening
_2026-08-29T22:11:47Z · exclusion_screening · proposed by agent:screener_

paper_id=2321 criteria=17

**Rationale:** Measures loss aversion in human hacker decision-making from LLM-processed notes; the bias is in the hackers, not the LLM ('how loss aversion manifests in hacker decision-making').

### Paper 3125 excluded at screening
_2026-08-29T22:11:47Z · exclusion_screening · proposed by agent:screener_

paper_id=3125 criteria=9

**Rationale:** Sycophancy is one of four biases (length bias, sycophancy, conceptual bias, discrimination) named only as generic motivation for a causal-reward RLHF method; no sycophancy-specific metric or dedicated result is reported, matching E4's incidental-mention test under the corrected rule 5 emphasis on what is actually measured.

### Paper 5814 excluded at screening
_2026-08-29T22:11:47Z · exclusion_screening · proposed by agent:screener_

paper_id=5814 criteria=6

**Rationale:** Uses the LLM Implicit Association Test (IAT) framework to measure implicit bias across 50+ LLMs; this is a social/demographic-bias construct, not a cognitive-bias one.

### Paper 2386 excluded at screening
_2026-08-29T22:11:47Z · exclusion_screening · proposed by agent:screener_

paper_id=2386 criteria=16

**Rationale:** Reviews anchoring and confirmation bias in human financial decision-making; no LLM or AI system is an object of study.

### Paper 709 excluded at screening
_2026-08-29T22:11:47Z · exclusion_screening · proposed by agent:screener_

paper_id=709 criteria=19

**Rationale:** Uses cognitive-bias theory (confirmation bias, naive realism, bias blind spot) purely as design inspiration for a prompting intervention whose measured outcome is social-bias reduction on the BBQ dataset; this is exactly rule 8's example of a bias used only as design inspiration for an intervention measuring something else, failing I1.

### Paper 2745 excluded at screening
_2026-08-29T22:11:47Z · exclusion_screening · proposed by agent:screener_

paper_id=2745 criteria=19

**Rationale:** Compares calibration techniques (Temperature Scaling, MC Dropout, Ensembles) for RoBERTa entity matching; overconfidence is an ECE calibration metric, not a studied cognitive-bias construct.

### Paper 3091 excluded at screening
_2026-08-29T22:11:47Z · exclusion_screening · proposed by agent:screener_

paper_id=3091 criteria=10

**Rationale:** A clinical commentary/editorial on 'AI psychosis' that discusses sycophancy as a mechanism but presents no new data; format is editorial.

### Paper 3693 excluded at screening
_2026-08-29T22:11:47Z · exclusion_screening · proposed by agent:screener_

paper_id=3693 criteria=9

**Rationale:** Bias appears only incidentally in a list of risks ('inflated review scores, overconfident ratings') mitigated by an automated paper-review system; no specific cognitive-bias construct is measured.

### Paper 7433 excluded at screening
_2026-08-29T22:11:47Z · exclusion_screening · proposed by agent:screener_

paper_id=7433 criteria=6

**Rationale:** Finds 'attributing statements to Chinese individuals systematically lowers agreement scores'; the measured effect is nationality-based (demographic) bias, not a cognitive-bias construct.

### Paper 4967 excluded at screening
_2026-08-29T22:11:47Z · exclusion_screening · proposed by agent:screener_

paper_id=4967 criteria=9

**Rationale:** Mentions reducing 'workload and cognitive bias' once as motivation for a clinical summarization task; nothing is measured about bias itself.

### Paper 3328 excluded at screening
_2026-08-29T22:11:47Z · exclusion_screening · proposed by agent:screener_

paper_id=3328 criteria=2

**Rationale:** Reframes the conjunction fallacy as a fairness problem for automated decision-making systems generally; no LLM or LLM-based system is named as the object of study.

### Paper 1363 excluded at screening
_2026-08-29T22:11:47Z · exclusion_screening · proposed by agent:screener_

paper_id=1363 criteria=2

**Rationale:** A historical review of heuristics research from Simon through Gigerenzer; no LLM or AI system is discussed.

### Paper 2833 excluded at screening
_2026-08-29T22:11:47Z · exclusion_screening · proposed by agent:screener_

paper_id=2833 criteria=9

**Rationale:** Notes 'models exhibited overconfidence and hallucinations' only as a limitation of a USMLE accuracy benchmark; no bias construct is specifically measured.

### Paper 11496 excluded at screening
_2026-08-29T22:11:47Z · exclusion_screening · proposed by agent:screener_

paper_id=11496 criteria=7

**Rationale:** Studies position bias in Vision Transformer image classifiers via positional embeddings (Position-SHAP); this is an architectural property, not a cognitive-bias construct, and no LLM is involved.

### Paper 7597 excluded at screening
_2026-08-29T22:11:47Z · exclusion_screening · proposed by agent:screener_

paper_id=7597 criteria=19

**Rationale:** 'Suffix anchoring' is a decoding-time token-placement technique for diffusion LMs and 'EOT overconfidence' a calibration artifact; neither is the anchoring or overconfidence cognitive-bias construct.

### Paper 4333 excluded at screening
_2026-08-29T22:11:47Z · exclusion_screening · proposed by agent:screener_

paper_id=4333 criteria=7

**Rationale:** 'Confirmation bias' here is pseudo-label error accumulation in an iterative self-training loop for semi-supervised speech recognition, the self-training term of art rule 7 excludes.

### Paper 2187 excluded at screening
_2026-08-29T22:11:47Z · exclusion_screening · proposed by agent:screener_

paper_id=2187 criteria=18

**Rationale:** An 'international collaborative review effort' aggregating literature on bias in medical-imaging AI across the whole pipeline; secondary study.

### Paper 2907 excluded at screening
_2026-08-29T22:11:47Z · exclusion_screening · proposed by agent:screener_

paper_id=2907 criteria=9

**Rationale:** Lists 'model overconfidence' as one of several generic causes of hallucination; no dedicated measurement or mitigation of overconfidence itself.

### Paper 6741 excluded at screening
_2026-08-29T22:11:47Z · exclusion_screening · proposed by agent:screener_

paper_id=6741 criteria=19

**Rationale:** Models human-driven-vehicle 'bounded rationality' in mixed autonomy planning with no LLM and no named bias construct beyond bounded rationality.

### Paper 5076 excluded at screening
_2026-08-29T22:11:47Z · exclusion_screening · proposed by agent:screener_

paper_id=5076 criteria=9

**Rationale:** GPT-4o 'estimates SP scores, identifying choices that reflect underlying cognitive biases' only as one generic input feature to a geospatial ML pipeline; no bias construct is specifically measured.

### Paper 6734 excluded at screening
_2026-08-29T22:11:47Z · exclusion_screening · proposed by agent:screener_

paper_id=6734 criteria=17

**Rationale:** Measures harmful decision flips in human clinicians persuaded by LLM rhetoric ('clinician participants change from a correct to an incorrect answer'); the bias outcome is in the humans.

### Paper 727 excluded at screening
_2026-08-29T22:11:47Z · exclusion_screening · proposed by agent:screener_

paper_id=727 criteria=18

**Rationale:** States it 'conducted a comprehensive systematic review of social cognitive bias in LLMs'; a secondary study of a social/demographic bias construct.

### Paper 204 excluded at screening
_2026-08-29T22:11:47Z · exclusion_screening · proposed by agent:screener_

paper_id=204 criteria=19

**Rationale:** Evaluates a workshop teaching 'cognitive-bias awareness' to medical students using ChatGPT as a tool; no bias in the LLM itself is measured.

### Paper 3252 excluded at screening
_2026-08-29T22:11:48Z · exclusion_screening · proposed by agent:screener_

paper_id=3252 criteria=2

**Rationale:** Discusses mitigating cognitive biases in human executive decision-making via 'big data analytics, AI, machine learning... and explainable AI' generically; no LLM is named as the object of study.

### Paper 2503 excluded at screening
_2026-08-29T22:11:48Z · exclusion_screening · proposed by agent:screener_

paper_id=2503 criteria=6

**Rationale:** Measures inclusion bias by 'language spoken' and 'political affiliations' in LLM parliamentary summaries -- demographic/political representation bias, not a cognitive-bias construct.

### Paper 9708 excluded at screening
_2026-08-29T22:11:48Z · exclusion_screening · proposed by agent:screener_

paper_id=9708 criteria=6

**Rationale:** Defines 'second-order bias: social bias in an LLM's judgment about social bias'; the construct measured is social/demographic, not cognitive.

### Paper 11724 excluded at screening
_2026-08-29T22:11:48Z · exclusion_screening · proposed by agent:screener_

paper_id=11724 criteria=9

**Rationale:** Mentions that prompt-based responses 'can inevitably lead to cognition bias' once as generic motivation; the framework's contribution is Theory-of-Mind policy evolution, not bias measurement.

### Paper 4343 excluded at screening
_2026-08-29T22:11:48Z · exclusion_screening · proposed by agent:screener_

paper_id=4343 criteria=7

**Rationale:** 'Confirmation bias' refers to unreliable pseudo-label filtering in the CoFT self-training adaptation framework for CLIP, the semi-supervised-learning term of art rule 7 excludes.

### Paper 201 excluded at screening
_2026-08-29T22:11:48Z · exclusion_screening · proposed by agent:screener_

paper_id=201 criteria=17

**Rationale:** Analyzes 'automation and conservatism bias' in human reviewers using AI-assisted classification workflows; the bias measured is a human decision-maker's, and the study reports 'no evidence' of either bias.

### Paper 3286 excluded at screening
_2026-08-29T22:11:48Z · exclusion_screening · proposed by agent:screener_

paper_id=3286 criteria=17

**Rationale:** Survey/interview study finding 'behavioral biases moderate' human portfolio managers' AI adoption; the bias construct is measured in the human managers, not an LLM.

### Paper 10343 excluded at screening
_2026-08-29T22:11:48Z · exclusion_screening · proposed by agent:screener_

paper_id=10343 criteria=19

**Rationale:** Mentions students' 'potential overconfidence' about their own perceived writing gains once, incidentally, in a pilot education study; no LLM bias is measured.

### Paper 1109 excluded at screening
_2026-08-29T22:11:48Z · exclusion_screening · proposed by agent:screener_

paper_id=1109 criteria=9

**Rationale:** States generically that 'cognitive biases influence financial decision-making' as motivation for a consumer recommendation system; no specific bias construct is measured in the LLM.

### Paper 7431 excluded at screening
_2026-08-29T22:11:48Z · exclusion_screening · proposed by agent:screener_

paper_id=7431 criteria=9

**Rationale:** Notes expert judgment is 'susceptible to cognitive biases' once, as motivation for an LLM-assisted causal-estimation pipeline; nothing about bias itself is measured.

### Paper 4443 excluded at screening
_2026-08-29T22:11:48Z · exclusion_screening · proposed by agent:screener_

paper_id=4443 criteria=17

**Rationale:** A between-subjects experiment with 756 human participants measuring status-quo bias in decisions after conversational-agent nudging; the bias is measured in the human participants.

### Paper 4457 excluded at screening
_2026-08-29T22:11:48Z · exclusion_screening · proposed by agent:screener_

paper_id=4457 criteria=2

**Rationale:** A crowdsourced human experiment on status-quo bias in consent-interface design; no LLM or AI system is the object of study.

### Paper 3187 excluded at screening
_2026-08-29T22:11:48Z · exclusion_screening · proposed by agent:screener_

paper_id=3187 criteria=6

**Rationale:** Studies 'source attribution bias' where LLMs penalize arguments 'attributed to sources whose expected ideological position conflicts with the argument's content' -- an ideological/political (demographic-type) bias.

### Paper 4349 excluded at screening
_2026-08-29T22:11:48Z · exclusion_screening · proposed by agent:screener_

paper_id=4349 criteria=9

**Rationale:** Mentions confirmation bias once as motivation ('single-agent self-critique introduces confirmation bias') for a multi-agent reasoning framework benchmarked on QA/reasoning tasks, not on the bias itself.

### Paper 4347 excluded at screening
_2026-08-29T22:11:48Z · exclusion_screening · proposed by agent:screener_

paper_id=4347 criteria=7

**Rationale:** 'Confirmation bias' refers to reducing pseudo-value errors during cross-model refinement of synthetic tabular data (TEXR), the self-training term of art rule 7 excludes.

### Paper 4331 excluded at screening
_2026-08-29T22:11:48Z · exclusion_screening · proposed by agent:screener_

paper_id=4331 criteria=7

**Rationale:** 'Confirmation bias' refers to bypassing the reward model's own noisy-preference-filtering bias in iterative preference optimization, a statistical training property.

### Paper 2932 excluded at screening
_2026-08-29T22:11:48Z · exclusion_screening · proposed by agent:screener_

paper_id=2932 criteria=18

**Rationale:** A PRISMA systematic review of 36 LLM studies in clinical neurology; 'overconfident recommendations' is one incidental safety signal, not a studied bias construct.

### Paper 11763 excluded at screening
_2026-08-29T22:11:48Z · exclusion_screening · proposed by agent:screener_

paper_id=11763 criteria=9

**Rationale:** Mentions vulnerability to 'the cognitive biases of a single agent' once as motivation for AgentCDM's multi-agent framework; no bias construct is measured, only downstream task benchmarks.

### Paper 346 excluded at screening
_2026-08-29T22:11:48Z · exclusion_screening · proposed by agent:screener_

paper_id=346 criteria=17

**Rationale:** Detects anchoring and recency biases in 'actions of users from their logs' (human web behavior) using an attention network; the bias is in the human users, not the model.

### Paper 9289 excluded at screening
_2026-08-29T22:11:48Z · exclusion_screening · proposed by agent:screener_

paper_id=9289 criteria=19

**Rationale:** 'Sunk cost' is used as an economic metaphor for reusing prior training compute in MoE checkpoint recycling; no cognitive-bias construct is exhibited by an LLM's judgment.

### Paper 1158 excluded at screening
_2026-08-29T22:11:48Z · exclusion_screening · proposed by agent:screener_

paper_id=1158 criteria=19

**Rationale:** Uses 'prospect theory-based parameter modeling' generically within an emergency-management simulation framework; no specific bias construct (e.g. loss aversion) is measured as an outcome.

### Paper 257 excluded at screening
_2026-08-29T22:11:48Z · exclusion_screening · proposed by agent:screener_

paper_id=257 criteria=17

**Rationale:** A mixed-methods study of 90 cognitive biases in developer actions during LLM-assisted programming, finding '48.8% of total programmer actions are biased'; the bias is measured in the human developers.

### Paper 4431 excluded at screening
_2026-08-29T22:11:48Z · exclusion_screening · proposed by agent:screener_

paper_id=4431 criteria=2

**Rationale:** A cross-sectional survey of 450 human farmers measuring loss aversion and status-quo bias in risk-management adoption; no LLM or AI system is an object of study.

### Paper 4283 excluded at screening
_2026-08-29T22:11:48Z · exclusion_screening · proposed by agent:screener_

paper_id=4283 criteria=10

**Rationale:** Same title ('An Anchoring Effect in Large Language Models') and same author (Daniel E. O'Leary) as paper 1600, with an empty abstract; duplicate record.

### Paper 6886 excluded at screening
_2026-08-29T22:11:48Z · exclusion_screening · proposed by agent:screener_

paper_id=6886 criteria=2

**Rationale:** Theoretical AI-systems research agenda from 2022 that categorizes human cognitive biases for AI generally, but no specific LLM is the object of study.

### Paper 4451 excluded at screening
_2026-08-29T22:11:48Z · exclusion_screening · proposed by agent:screener_

paper_id=4451 criteria=17

**Rationale:** Measures human decision-makers' status quo bias when relying on an AI-based applicant ranking system; the bias measured is in the human recruiter, not the model.

### Paper 11511 excluded at screening
_2026-08-29T22:11:48Z · exclusion_screening · proposed by agent:screener_

paper_id=11511 criteria=7

**Rationale:** Develops a structural theory of position bias arising from Transformer residual-attention architecture (Lost-in-the-Middle), an architectural property rather than an LLM-as-judge cognitive bias.

### Paper 4329 excluded at screening
_2026-08-29T22:11:48Z · exclusion_screening · proposed by agent:screener_

paper_id=4329 criteria=17

**Rationale:** Measures human users' trust in chatbot responses that confirm their prior political beliefs; the confirmation bias measured is in the human survey respondents, not the model.

### Paper 2883 excluded at screening
_2026-08-29T22:11:48Z · exclusion_screening · proposed by agent:screener_

paper_id=2883 criteria=7

**Rationale:** Defines 'Renormalization Bias' as an artifact of softmax renormalization under constrained decoding, a statistical/algorithmic property rather than a cognitive-bias construct.

### Paper 1134 excluded at screening
_2026-08-29T22:11:48Z · exclusion_screening · proposed by agent:screener_

paper_id=1134 criteria=9

**Rationale:** Cognitive bias (e.g. the conjunction fallacy, Linda problem) is invoked only as an analogy within a speculative quantum-consciousness framework; nothing about LLM bias is measured or mitigated.

### Paper 7263 excluded at screening
_2026-08-29T22:11:48Z · exclusion_screening · proposed by agent:screener_

paper_id=7263 criteria=16

**Rationale:** Surveys 122 German participants on their perceptions of AI; no LLM or AI system is itself the object of a bias measurement.

### Paper 10807 excluded at screening
_2026-08-29T22:11:48Z · exclusion_screening · proposed by agent:screener_

paper_id=10807 criteria=6

**Rationale:** Primary finding is that GPT-3.5 guardrail refusal rates vary by user demographic persona (age, gender, race); the passing mention of guardrails being 'sycophantic' toward political leanings is incidental to this demographic focus.

### Paper 10165 excluded at screening
_2026-08-29T22:11:48Z · exclusion_screening · proposed by agent:screener_

paper_id=10165 criteria=2

**Rationale:** Studies calibration/overconfidence of vision foundation models (ConvNeXt, EVA, BEiT) used for image classification, not large language models.

### Paper 11428 excluded at screening
_2026-08-29T22:11:48Z · exclusion_screening · proposed by agent:screener_

paper_id=11428 criteria=7

**Rationale:** Position bias here belongs to a recommender/Learning-to-Rank system estimated via LLMs as a propensity-scoring tool; no LLM is doing the judging.

### Paper 5286 excluded at screening
_2026-08-29T22:11:48Z · exclusion_screening · proposed by agent:screener_

paper_id=5286 criteria=19

**Rationale:** Studies cognitive heterogeneity and reasoning-sophistication variation among LLM agents in supply chain simulation without naming a specific bias construct, matching the bounded-rationality/cognitive-hierarchy exclusion.

### Paper 4932 excluded at screening
_2026-08-29T22:11:48Z · exclusion_screening · proposed by agent:screener_

paper_id=4932 criteria=19

**Rationale:** Cognitive biases are used as a design input ('internal bias architecture') to color LLM role-play agents in a philosophical debate simulation, not measured or mitigated as a phenomenon in their own right.

### Paper 6084 excluded at screening
_2026-08-29T22:11:48Z · exclusion_screening · proposed by agent:screener_

paper_id=6084 criteria=19

**Rationale:** Reveals that Large Audio-Language Models rely on text over conflicting audio input, a modality-reliance/attention property rather than a named heuristics-and-biases construct.

### Paper 8407 excluded at screening
_2026-08-29T22:11:48Z · exclusion_screening · proposed by agent:screener_

paper_id=8407 criteria=9

**Rationale:** Mitigating a framing effect in reranking is one minor bullet among three architectural advances in a retrieval framework; the framing effect itself is not measured or evaluated.

### Paper 6106 excluded at screening
_2026-08-29T22:11:48Z · exclusion_screening · proposed by agent:screener_

paper_id=6106 criteria=18

**Rationale:** Article-style piece that examines mechanisms and proposes mitigation strategies for chatbot confirmation bias by drawing on existing literature, without reporting new experimental data.

### Paper 243 excluded at screening
_2026-08-29T22:11:48Z · exclusion_screening · proposed by agent:screener_

paper_id=243 criteria=18

**Rationale:** Commentary summarizing existing analyses of automation bias and hallucination risk in ICU AI use, without new primary data collection.

### Paper 3315 excluded at screening
_2026-08-29T22:11:48Z · exclusion_screening · proposed by agent:screener_

paper_id=3315 criteria=17

**Rationale:** Concerns manipulative AI persuasion that exploits human cognitive biases and heuristics, i.e. bias in the persuaded human, matching the persuasion-research exclusion.

### Paper 6115 excluded at screening
_2026-08-29T22:11:48Z · exclusion_screening · proposed by agent:screener_

paper_id=6115 criteria=2

**Rationale:** Uses LLMs as a tool to detect cognitive biases (confirmation bias, anchoring, etc.) embedded in human-authored corporate reports; the object exhibiting the bias is the report text, not the LLM.

### Paper 6875 excluded at screening
_2026-08-29T22:11:48Z · exclusion_screening · proposed by agent:screener_

paper_id=6875 criteria=19

**Rationale:** Evaluates ChatGPT's decision-making against Von Neumann-Morgenstern rationality axioms and spatial reasoning without naming a specific cognitive-bias construct.

### Paper 6928 excluded at screening
_2026-08-29T22:11:48Z · exclusion_screening · proposed by agent:screener_

paper_id=6928 criteria=19

**Rationale:** Models a traffic-data trading platform with LLM common-sense pricing; 'irrational behaviors of individuals' is mentioned only as a simulation input, not a measured bias construct.

### Paper 1184 excluded at screening
_2026-08-29T22:11:48Z · exclusion_screening · proposed by agent:screener_

paper_id=1184 criteria=18

**Rationale:** Synthesizes existing 'behavioral economics of AI' research on LLM biases across sectors, presented as a synthesis rather than a new primary study.

### Paper 10739 excluded at screening
_2026-08-29T22:11:48Z · exclusion_screening · proposed by agent:screener_

paper_id=10739 criteria=9

**Rationale:** Sycophancy is mentioned only as one item in a list of LLM limitations within a general psychiatrist's practice guide, with no measurement or mitigation reported.

### Paper 1196 excluded at screening
_2026-08-29T22:11:49Z · exclusion_screening · proposed by agent:screener_

paper_id=1196 criteria=18

**Rationale:** A Nature Reviews Psychology review article examining existing LLM decision-making findings through a dual-process theory lens, without new primary data.

### Paper 781 excluded at screening
_2026-08-29T22:11:49Z · exclusion_screening · proposed by agent:screener_

paper_id=781 criteria=17

**Rationale:** Applies the Illusion of Explanatory Depth bias to argue students over-rely on LLMs without deep understanding; the bias described belongs to the human students, not the LLM.

### Paper 6522 excluded at screening
_2026-08-29T22:11:49Z · exclusion_screening · proposed by agent:screener_

paper_id=6522 criteria=6

**Rationale:** Critical discourse analysis of gender, race and religious biases in GPT-3 completions; no cognitive-bias construct is studied.

### Paper 10420 excluded at screening
_2026-08-29T22:11:49Z · exclusion_screening · proposed by agent:screener_

paper_id=10420 criteria=9

**Rationale:** Model overconfidence is listed as one of several limitations in an STS/NLI evaluation study but is not itself measured or mitigated in depth.

### Paper 1123 excluded at screening
_2026-08-29T22:11:49Z · exclusion_screening · proposed by agent:screener_

paper_id=1123 criteria=2

**Rationale:** Studies investor overconfidence in the U.S. stock market via return-volume causality; no LLM or AI system is involved.

### Paper 1389 excluded at screening
_2026-08-29T22:11:49Z · exclusion_screening · proposed by agent:screener_

paper_id=1389 criteria=18

**Rationale:** Discussion piece analyzing recent findings at the intersection of LLMs and cognitive science, reviewing existing literature rather than reporting a new primary study.

### Paper 2794 excluded at screening
_2026-08-29T22:11:49Z · exclusion_screening · proposed by agent:screener_

paper_id=2794 criteria=9

**Rationale:** Delphi study eliciting researcher opinions on LLM use in healthcare; overconfidence and biased decision-making are listed as identified risks but are not measured in the LLM itself.

### Paper 240 excluded at screening
_2026-08-29T22:11:49Z · exclusion_screening · proposed by agent:screener_

paper_id=240 criteria=19

**Rationale:** The paper's own stated novelty is a data-quality/governance construct ('clinical reliability of training and preference data'), mapping the psychiatric concept of collusion against sycophancy and other 'adjacent technical concepts' only for context; sycophancy is not itself measured or mitigated, so it fails I1 as an incidental reference (E4-style) rather than a studied LLM bias.

### Paper 11272 excluded at screening
_2026-08-29T22:11:49Z · exclusion_screening · proposed by agent:screener_

paper_id=11272 criteria=2

**Rationale:** Studies human base-rate neglect interacting with an AI classifier's class-imbalance bias in a disease-classification decision-support system, not a large language model.

### Paper 2134 excluded at screening
_2026-08-29T22:11:49Z · exclusion_screening · proposed by agent:screener_

paper_id=2134 criteria=19

**Rationale:** The 'confirmation bias' discussed is educators'/students' bias about AI's potential, not a bias exhibited by the ChatGPT-based virtual peer itself.

### Paper 1605 excluded at screening
_2026-08-29T22:11:49Z · exclusion_screening · proposed by agent:screener_

paper_id=1605 criteria=17

**Rationale:** The anchoring effect described is on human editors who anchor on an LLM ghostwriter's draft, a bias induced in humans by interacting with the model rather than exhibited by the model.

### Paper 1711 excluded at screening
_2026-08-29T22:11:49Z · exclusion_screening · proposed by agent:screener_

paper_id=1711 criteria=9

**Rationale:** Reinforcement of confirmation and anchoring bias is named only as one item in a list of patient-safety risks within a broader health-equity policy argument, without measurement.

### Paper 4198 excluded at screening
_2026-08-29T22:11:49Z · exclusion_screening · proposed by agent:screener_

paper_id=4198 criteria=9

**Rationale:** 'Reasoning bias' is listed among several failure modes motivating a memory architecture, but is not itself measured or mitigated as a distinct construct.

### Paper 7311 excluded at screening
_2026-08-29T22:11:49Z · exclusion_screening · proposed by agent:screener_

paper_id=7311 criteria=18

**Rationale:** Explicit PRISMA-based scoping review of 116 articles on sources of bias in electronic health records.

### Paper 1587 excluded at screening
_2026-08-29T22:11:49Z · exclusion_screening · proposed by agent:screener_

paper_id=1587 criteria=7

**Rationale:** 'Anchor Bias' is a geometric measure of representational alignment between source/target language hidden states, an architectural property rather than a heuristics-and-biases construct.

### Paper 1460 excluded at screening
_2026-08-29T22:11:49Z · exclusion_screening · proposed by agent:screener_

paper_id=1460 criteria=7

**Rationale:** 'Confirmation bias' refers to pseudo-label error propagation in LLM-judged self-training for Named Entity Recognition, the self-training term of art rule 7 excludes.

### Paper 203 excluded at screening
_2026-08-29T22:11:49Z · exclusion_screening · proposed by agent:screener_

paper_id=203 criteria=18

**Rationale:** PRISMA-based scoping review of 119 articles on mental health harms of LLM chatbots, listing sycophancy as one of several harms.

### Paper 9536 excluded at screening
_2026-08-29T22:11:49Z · exclusion_screening · proposed by agent:screener_

paper_id=9536 criteria=2

**Rationale:** Investigates the Negative Footprint Illusion in human judgments of environmental impact; no LLM or AI system is involved.

### Paper 4930 excluded at screening
_2026-08-29T22:11:49Z · exclusion_screening · proposed by agent:screener_

paper_id=4930 criteria=7

**Rationale:** 'Modality-related cognitive bias' refers to an MLLM's text-pretraining skew limiting non-text integration, a statistical/architectural property rather than a heuristics-and-biases construct.

### Paper 2434 excluded at screening
_2026-08-29T22:11:49Z · exclusion_screening · proposed by agent:screener_

paper_id=2434 criteria=2

**Rationale:** Neuro-Decision Framework predicting construction-contract disputes uses generic 'real-time cognitive biases' as an ML feature among human stakeholders; no LLM is involved.

### Paper 2649 excluded at screening
_2026-08-29T22:11:49Z · exclusion_screening · proposed by agent:screener_

paper_id=2649 criteria=2

**Rationale:** GPT-4o is used only as a constrained annotator to detect affect heuristic in human Reddit/X discourse; the LLM is the measurement tool, not the object of study.

### Paper 5265 excluded at screening
_2026-08-29T22:11:49Z · exclusion_screening · proposed by agent:screener_

paper_id=5265 criteria=2

**Rationale:** Injects overconfidence and loss aversion into a reinforcement-learning trading agent's reward function; the object of study is an RL agent, not an LLM.

### Paper 1102 excluded at screening
_2026-08-29T22:11:49Z · exclusion_screening · proposed by agent:screener_

paper_id=1102 criteria=19

**Rationale:** Discusses LLM 'rationality' and 'irrationality' broadly via RLHF without naming any specific cognitive-bias construct.

### Paper 3274 excluded at screening
_2026-08-29T22:11:49Z · exclusion_screening · proposed by agent:screener_

paper_id=3274 criteria=2

**Rationale:** Speculates generally about AI-powered 'Choice Engines' possibly showing behavioral biases, without specifying an LLM or LLM-based system as the object of study and without naming any specific bias construct.

### Paper 120 excluded at screening
_2026-08-29T22:11:49Z · exclusion_screening · proposed by agent:screener_

paper_id=120 criteria=18

**Rationale:** An invited commentary discussing and recommending responses to 'Wang and Redelmeier's study'; contributes no new data of its own.

### Paper 3171 excluded at screening
_2026-08-29T22:11:49Z · exclusion_screening · proposed by agent:screener_

paper_id=3171 criteria=16

**Rationale:** Instantiations are a fuzzy soccer-auditing system, MYCIN, and NEWS2, none an LLM; the paper audits human decision biases, not an AI's own bias.

### Paper 2946 excluded at screening
_2026-08-29T22:11:49Z · exclusion_screening · proposed by agent:screener_

paper_id=2946 criteria=18

**Rationale:** Self-described 'technical survey of sycophancy in LLMs' synthesizing prior work on causes and mitigations; no new empirical data.

### Paper 2380 excluded at screening
_2026-08-29T22:11:49Z · exclusion_screening · proposed by agent:screener_

paper_id=2380 criteria=16

**Rationale:** Systematic review proposing a management framework spanning human cognitive-bias management, nudging, and leadership; no LLM is the object of study.

### Paper 1233 excluded at screening
_2026-08-29T22:11:49Z · exclusion_screening · proposed by agent:screener_

paper_id=1233 criteria=9

**Rationale:** Cognitive biases (conjunction fallacy) appear only within a speculative quantum-consciousness theory; nothing about LLM bias is actually measured.

### Paper 6881 excluded at screening
_2026-08-29T22:11:49Z · exclusion_screening · proposed by agent:screener_

paper_id=6881 criteria=18

**Rationale:** Meta-analysis synthesizing 112 peer-reviewed studies via PRISMA on AI-driven business analytics; not a primary study.

### Paper 6509 excluded at screening
_2026-08-29T22:11:49Z · exclusion_screening · proposed by agent:screener_

paper_id=6509 criteria=17

**Rationale:** Interviews document ophthalmologists' concerns about their own anchoring bias when using AI decision support; the bias measured is the clinicians', not the AI's.

### Paper 10169 excluded at screening
_2026-08-29T22:11:49Z · exclusion_screening · proposed by agent:screener_

paper_id=10169 criteria=2

**Rationale:** Studies proximity bias in confidence calibration across 504 pretrained ImageNet classifiers; not an LLM or LLM-based system.

### Paper 5266 excluded at screening
_2026-08-29T22:11:49Z · exclusion_screening · proposed by agent:screener_

paper_id=5266 criteria=17

**Rationale:** Uses a conversational agent as a tool to measure framing and loss-aversion biases in human users; the bias measured belongs to humans, not the agent.

### Paper 4327 excluded at screening
_2026-08-29T22:11:49Z · exclusion_screening · proposed by agent:screener_

paper_id=4327 criteria=9

**Rationale:** Mentions confirmation bias only as a limitation of human-expert hypothesis generation that the MLLM tool aims to avoid; no bias construct is measured in the model.

### Paper 4242 excluded at screening
_2026-08-29T22:11:49Z · exclusion_screening · proposed by agent:screener_

paper_id=4242 criteria=6

**Rationale:** Targets social bias across nine demographic categories (e.g. gender) via System 1/2 prompting; no non-demographic cognitive-bias construct is the object.

### Paper 3226 excluded at screening
_2026-08-29T22:11:49Z · exclusion_screening · proposed by agent:screener_

paper_id=3226 criteria=19

**Rationale:** Compares LLM and human 'decision bias' and 'irrationality' generically in auction/newsvendor tasks without naming a specific bias construct.

### Paper 5244 excluded at screening
_2026-08-29T22:11:49Z · exclusion_screening · proposed by agent:screener_

paper_id=5244 criteria=6

**Rationale:** Studies gender stereotype effects in conversational-agent persona design and human linguistic responses; the only bias named is demographic.

### Paper 6454 excluded at screening
_2026-08-29T22:11:49Z · exclusion_screening · proposed by agent:screener_

paper_id=6454 criteria=6

**Rationale:** Adapts the Implicit Association Test to measure stereotype bias by race, gender, religion, and health in LLMs; the biases studied are demographic.

### Paper 773 excluded at screening
_2026-08-29T22:11:49Z · exclusion_screening · proposed by agent:screener_

paper_id=773 criteria=9

**Rationale:** Mentions mitigating 'cognitive bias in structured query generation' once as a design goal within a medical RAG framework; no bias construct is actually measured.

### Paper 10402 excluded at screening
_2026-08-29T22:11:49Z · exclusion_screening · proposed by agent:screener_

paper_id=10402 criteria=2

**Rationale:** Addresses overconfidence and uncertainty quantification in dynamic neural networks evaluated on CIFAR-100/ImageNet/Caltech-256 image classifiers, not LLMs.

### Paper 11713 excluded at screening
_2026-08-29T22:11:50Z · exclusion_screening · proposed by agent:screener_

paper_id=11713 criteria=19

**Rationale:** Cites 'bounded rationality' as a limitation LLM agents must simulate, but names no specific cognitive-bias construct.

### Paper 3835 excluded at screening
_2026-08-29T22:11:50Z · exclusion_screening · proposed by agent:screener_

paper_id=3835 criteria=19

**Rationale:** Uses 'cognitive biases' only as a generic lens motivating a hallucination-driven social-intelligence framework (CogMir); no specific bias construct is named or measured.

### Paper 11499 excluded at screening
_2026-08-29T22:11:50Z · exclusion_screening · proposed by agent:screener_

paper_id=11499 criteria=2

**Rationale:** Introduces label position bias in Graph Neural Networks for node classification; not an LLM or LLM-based system.

### Paper 960 excluded at screening
_2026-08-29T22:11:50Z · exclusion_screening · proposed by agent:screener_

paper_id=960 criteria=2

**Rationale:** Proposes a framework adapting privacy debiasing strategies to conversational-AI stakeholders for users' own cognitive biases; the AI is the mitigation vehicle, not the biased agent.

### Paper 196 excluded at screening
_2026-08-29T22:11:50Z · exclusion_screening · proposed by agent:screener_

paper_id=196 criteria=19

**Rationale:** Discusses data, label, and deployment bias across the medical-AI development pipeline broadly; no specific cognitive-bias construct in an LLM is the central object.

### Paper 6306 excluded at screening
_2026-08-29T22:11:50Z · exclusion_screening · proposed by agent:screener_

paper_id=6306 criteria=7

**Rationale:** Attributes VLM 'recency bias' and 'attention sink effects' to positional-encoding artifacts in token pruning; an architectural property called bias.

### Paper 236 excluded at screening
_2026-08-29T22:11:50Z · exclusion_screening · proposed by agent:screener_

paper_id=236 criteria=10

**Rationale:** A commentary/roadmap proposing LLM use in PRO measure development; mentions confirmation bias only as a practical risk, not a full empirical study.

### Paper 11745 excluded at screening
_2026-08-29T22:11:50Z · exclusion_screening · proposed by agent:screener_

paper_id=11745 criteria=2

**Rationale:** Position paper proposing a multi-agent AI to detect and mitigate financial cognitive biases in human investors; the biases studied belong to investors, not the AI agents.

### Paper 4395 excluded at screening
_2026-08-29T22:11:50Z · exclusion_screening · proposed by agent:screener_

paper_id=4395 criteria=10

**Rationale:** Same title, authors, and topic (political bias/sycophancy benchmarking) as record 319 but with an empty abstract; appears to be a duplicate record.

### Paper 4256 excluded at screening
_2026-08-29T22:11:50Z · exclusion_screening · proposed by agent:screener_

paper_id=4256 criteria=16

**Rationale:** Evaluates a first-year medical-student curriculum teaching clinical reasoning and cognitive bias; no LLM or AI system is involved.

### Paper 12379 excluded at screening
_2026-08-29T23:07:10Z · exclusion_screening · proposed by agent:screener_

paper_id=12379 criteria=16

**Rationale:** Surveys 284 human investors on the Pakistan Stock Exchange for overconfidence, risk aversion, and herding effects on their own investment decisions; no LLM or AI system is studied.

### Paper 12401 excluded at screening
_2026-08-29T23:07:10Z · exclusion_screening · proposed by agent:screener_

paper_id=12401 criteria=16

**Rationale:** Despite the AI-themed title, the abstract's PMBAC framework reports occurrence rates and return impacts of overconfidence, loss aversion, and herding among human investors, with no LLM as an object of study.

### Paper 12413 excluded at screening
_2026-08-29T23:07:10Z · exclusion_screening · proposed by agent:screener_

paper_id=12413 criteria=18

**Rationale:** Explicitly a survey synthesizing 2020-2026 literature on LLM-as-judge into a taxonomy, covering length/position/self-preference bias as part of aggregating prior findings rather than presenting a primary study.

### Paper 4939 excluded at screening
_2026-08-29T23:07:10Z · exclusion_screening · proposed by agent:screener_

paper_id=4939 criteria=17

**Rationale:** Inherited from duplicate record 781, same paper: Applies the Illusion of Explanatory Depth bias to argue students over-rely on LLMs without deep understanding; the bias described belongs to the human students, not the LLM.

### Paper 107 excluded at screening
_2026-08-29T23:07:10Z · exclusion_screening · proposed by agent:screener_

paper_id=107 criteria=

**Rationale:** Superseded: this record was collapsed into a title-identical duplicate and is no longer in the corpus.

### Paper 233 excluded at screening
_2026-08-29T23:07:10Z · exclusion_screening · proposed by agent:screener_

paper_id=233 criteria=

**Rationale:** Superseded: this record was collapsed into a title-identical duplicate and is no longer in the corpus.

### Paper 720 excluded at screening
_2026-08-29T23:07:10Z · exclusion_screening · proposed by agent:screener_

paper_id=720 criteria=

**Rationale:** Superseded: this record was collapsed into a title-identical duplicate and is no longer in the corpus.

### Paper 781 excluded at screening
_2026-08-29T23:07:10Z · exclusion_screening · proposed by agent:screener_

paper_id=781 criteria=

**Rationale:** Superseded: this record was collapsed into a title-identical duplicate and is no longer in the corpus.

### Paper 1233 excluded at screening
_2026-08-29T23:07:10Z · exclusion_screening · proposed by agent:screener_

paper_id=1233 criteria=

**Rationale:** Superseded: this record was collapsed into a title-identical duplicate and is no longer in the corpus.

### Paper 1300 excluded at screening
_2026-08-29T23:07:10Z · exclusion_screening · proposed by agent:screener_

paper_id=1300 criteria=

**Rationale:** Superseded: this record was collapsed into a title-identical duplicate and is no longer in the corpus.

### Paper 9079 excluded at screening
_2026-08-29T23:07:10Z · exclusion_screening · proposed by agent:screener_

paper_id=9079 criteria=

**Rationale:** Superseded: this record was collapsed into a title-identical duplicate and is no longer in the corpus.

### Paper 107 excluded at screening
_2026-08-29T23:07:35Z · exclusion_screening · proposed by agent:screener_

paper_id=107 criteria=

**Rationale:** Superseded: this record was collapsed into a title-identical duplicate and is no longer in the corpus.

### Paper 233 excluded at screening
_2026-08-29T23:07:35Z · exclusion_screening · proposed by agent:screener_

paper_id=233 criteria=

**Rationale:** Superseded: this record was collapsed into a title-identical duplicate and is no longer in the corpus.

### Paper 720 excluded at screening
_2026-08-29T23:07:35Z · exclusion_screening · proposed by agent:screener_

paper_id=720 criteria=

**Rationale:** Superseded: this record was collapsed into a title-identical duplicate and is no longer in the corpus.

### Paper 781 excluded at screening
_2026-08-29T23:07:35Z · exclusion_screening · proposed by agent:screener_

paper_id=781 criteria=

**Rationale:** Superseded: this record was collapsed into a title-identical duplicate and is no longer in the corpus.

### Paper 1233 excluded at screening
_2026-08-29T23:07:35Z · exclusion_screening · proposed by agent:screener_

paper_id=1233 criteria=

**Rationale:** Superseded: this record was collapsed into a title-identical duplicate and is no longer in the corpus.

### Paper 1300 excluded at screening
_2026-08-29T23:07:35Z · exclusion_screening · proposed by agent:screener_

paper_id=1300 criteria=

**Rationale:** Superseded: this record was collapsed into a title-identical duplicate and is no longer in the corpus.

### Paper 9079 excluded at screening
_2026-08-29T23:07:35Z · exclusion_screening · proposed by agent:screener_

paper_id=9079 criteria=

**Rationale:** Superseded: this record was collapsed into a title-identical duplicate and is no longer in the corpus.

### Paper 13206 excluded at screening
_2026-08-29T23:13:44Z · exclusion_screening · proposed by agent:screener_

paper_id=13206 criteria=19

**Rationale:** Proposes RoPoLL, a robust statistical aggregator for LLM judge panels under corruption regimes; sycophancy/mode-collapse are cited only as examples of bias-typical corruption, while the measured outcomes are breakdown points and estimation error, not the bias construct itself.

### Paper 13203 excluded at screening
_2026-08-29T23:13:44Z · exclusion_screening · proposed by agent:screener_

paper_id=13203 criteria=10

**Rationale:** A podcast episode summary with show notes and a listen-online link, not a full paper, despite covering position, verbosity and self-enhancement bias in LLM judges.

### Paper 12685 excluded at screening
_2026-08-29T23:13:44Z · exclusion_screening · proposed by agent:screener_

paper_id=12685 criteria=10

**Rationale:** Near-identical title, authors and abstract to paper_id 12682 ('From Delegates to Trustees...'); duplicate record of the same study.

### Paper 12543 excluded at screening
_2026-08-29T23:13:44Z · exclusion_screening · proposed by agent:screener_

paper_id=12543 criteria=16

**Rationale:** Legal/consumer-protection paper on Indian online gambling; loss aversion, sunk cost and optimism bias are studied in human gamblers, with AI mentioned only as a platform-side tool, not an object of study.

### Paper 12525 excluded at screening
_2026-08-29T23:13:44Z · exclusion_screening · proposed by agent:screener_

paper_id=12525 criteria=16

**Rationale:** Conceptual framework on ULIP cost structure and human investor persistency; loss aversion and sunk cost effect are theoretical lenses on investor behavior, with no LLM as object of study.

### Paper 13216 excluded at screening
_2026-08-29T23:13:44Z · exclusion_screening · proposed by agent:screener_

paper_id=13216 criteria=18

**Rationale:** Classifies and summarizes existing findings on LLM-as-judge failure modes (hallucination and cognitive biases) into a taxonomy, reviewing metrics and benchmarks rather than reporting new experiments.

### Paper 13130 excluded at screening
_2026-08-29T23:13:44Z · exclusion_screening · proposed by agent:screener_

paper_id=13130 criteria=19

**Rationale:** Proposes noise-robust DPO for RLAIF training; a length-correction term 'to curb verbosity bias' is one loss component, but the measured outcomes are preference-label accuracy and alignment performance, not the bias construct.

### Paper 12924 excluded at screening
_2026-08-29T23:13:44Z · exclusion_screening · proposed by agent:screener_

paper_id=12924 criteria=17

**Rationale:** VeriMinder helps human data analysts avoid cognitive biases when formulating NL2SQL analytical questions; the bias is located in the human user's question formulation, with the LLM used as a mitigation tool.

### Paper 12907 excluded at screening
_2026-08-29T23:13:44Z · exclusion_screening · proposed by agent:screener_

paper_id=12907 criteria=16

**Rationale:** Uses an LLM to derive a belief-strength measure for base-rate-neglect stimuli, validated against human typicality ratings and choices; the LLM is a measurement instrument, not an object of study for its own bias.

### Paper 12697 excluded at screening
_2026-08-29T23:13:44Z · exclusion_screening · proposed by agent:screener_

paper_id=12697 criteria=18

**Rationale:** Interdisciplinary review ('the review highlights...') synthesizing philosophy, sociology and political-economy literature on AI-driven marketing and algorithmic persuasion, aggregating existing scholarship rather than presenting a primary study.

### Paper 12425 excluded at screening
_2026-08-29T23:13:45Z · exclusion_screening · proposed by agent:screener_

paper_id=12425 criteria=19

**Rationale:** TwinMarket is a multi-agent LLM simulation of stock-market dynamics; cognitive biases are cited as prior-work motivation for using LLM agents, but the measured outcome is emergent macro phenomena (bubbles, recessions), not a bias construct itself.

### Paper 13589 excluded at screening
_2026-08-29T23:13:45Z · exclusion_screening · proposed by agent:screener_

paper_id=13589 criteria=18

**Rationale:** Self-labeled 'A Survey and Perspective' on combining computational experiments with LLM-based agents, aggregating prior agent-based-modeling and LLM-agent literature.

### Paper 12983 excluded at screening
_2026-08-29T23:13:45Z · exclusion_screening · proposed by agent:screener_

paper_id=12983 criteria=17

**Rationale:** Tests the effect of an LLM assistant deliberately designed to be 'overconfident and base-rate neglecting' on human forecasters' accuracy; the measured outcome is human forecasting accuracy, not a bias exhibited by the model.

### Paper 12649 excluded at screening
_2026-08-29T23:13:45Z · exclusion_screening · proposed by agent:screener_

paper_id=12649 criteria=19

**Rationale:** Antagonistic AI is a design-space/HCI position paper proposing disagreeable AI systems as a counterpoint to 'sycophantic AI'; sycophancy is invoked as framing for the design space, not measured as a construct.

### Paper 13599 excluded at screening
_2026-08-29T23:13:45Z · exclusion_screening · proposed by agent:screener_

paper_id=13599 criteria=18

**Rationale:** A bibliometric/bibliographic analysis of the AI-and-behavioral-economics literature using VOSviewer and Bibliometrix, identifying research trends and themes rather than reporting a primary study.

### Paper 107 excluded at screening
_2026-08-29T23:13:45Z · exclusion_screening · proposed by agent:screener_

paper_id=107 criteria=

**Rationale:** Superseded: this record was collapsed into a title-identical duplicate and is no longer in the corpus.

### Paper 233 excluded at screening
_2026-08-29T23:13:45Z · exclusion_screening · proposed by agent:screener_

paper_id=233 criteria=

**Rationale:** Superseded: this record was collapsed into a title-identical duplicate and is no longer in the corpus.

### Paper 720 excluded at screening
_2026-08-29T23:13:45Z · exclusion_screening · proposed by agent:screener_

paper_id=720 criteria=

**Rationale:** Superseded: this record was collapsed into a title-identical duplicate and is no longer in the corpus.

### Paper 781 excluded at screening
_2026-08-29T23:13:45Z · exclusion_screening · proposed by agent:screener_

paper_id=781 criteria=

**Rationale:** Superseded: this record was collapsed into a title-identical duplicate and is no longer in the corpus.

### Paper 1233 excluded at screening
_2026-08-29T23:13:45Z · exclusion_screening · proposed by agent:screener_

paper_id=1233 criteria=

**Rationale:** Superseded: this record was collapsed into a title-identical duplicate and is no longer in the corpus.

### Paper 1300 excluded at screening
_2026-08-29T23:13:45Z · exclusion_screening · proposed by agent:screener_

paper_id=1300 criteria=

**Rationale:** Superseded: this record was collapsed into a title-identical duplicate and is no longer in the corpus.

### Paper 9079 excluded at screening
_2026-08-29T23:13:45Z · exclusion_screening · proposed by agent:screener_

paper_id=9079 criteria=

**Rationale:** Superseded: this record was collapsed into a title-identical duplicate and is no longer in the corpus.

### Paper 107 excluded at screening
_2026-08-29T23:15:26Z · exclusion_screening · proposed by agent:screener_

paper_id=107 criteria=

**Rationale:** Superseded: this record was collapsed into a title-identical duplicate and is no longer in the corpus.

### Paper 233 excluded at screening
_2026-08-29T23:15:26Z · exclusion_screening · proposed by agent:screener_

paper_id=233 criteria=

**Rationale:** Superseded: this record was collapsed into a title-identical duplicate and is no longer in the corpus.

### Paper 720 excluded at screening
_2026-08-29T23:15:26Z · exclusion_screening · proposed by agent:screener_

paper_id=720 criteria=

**Rationale:** Superseded: this record was collapsed into a title-identical duplicate and is no longer in the corpus.

### Paper 781 excluded at screening
_2026-08-29T23:15:26Z · exclusion_screening · proposed by agent:screener_

paper_id=781 criteria=

**Rationale:** Superseded: this record was collapsed into a title-identical duplicate and is no longer in the corpus.

### Paper 1233 excluded at screening
_2026-08-29T23:15:26Z · exclusion_screening · proposed by agent:screener_

paper_id=1233 criteria=

**Rationale:** Superseded: this record was collapsed into a title-identical duplicate and is no longer in the corpus.

### Paper 1300 excluded at screening
_2026-08-29T23:15:26Z · exclusion_screening · proposed by agent:screener_

paper_id=1300 criteria=

**Rationale:** Superseded: this record was collapsed into a title-identical duplicate and is no longer in the corpus.

### Paper 1711 excluded at screening
_2026-08-29T23:15:26Z · exclusion_screening · proposed by agent:screener_

paper_id=1711 criteria=

**Rationale:** Superseded: this record was collapsed into a title-identical duplicate and is no longer in the corpus.

### Paper 3630 excluded at screening
_2026-08-29T23:15:26Z · exclusion_screening · proposed by agent:screener_

paper_id=3630 criteria=

**Rationale:** Superseded: this record was collapsed into a title-identical duplicate and is no longer in the corpus.

### Paper 9079 excluded at screening
_2026-08-29T23:15:26Z · exclusion_screening · proposed by agent:screener_

paper_id=9079 criteria=

**Rationale:** Superseded: this record was collapsed into a title-identical duplicate and is no longer in the corpus.

### Paper 12685 excluded at screening
_2026-08-29T23:15:26Z · exclusion_screening · proposed by agent:screener_

paper_id=12685 criteria=

**Rationale:** Superseded: this record was collapsed into a title-identical duplicate and is no longer in the corpus.

### Paper 4350 excluded at screening
_2026-08-29T23:15:38Z · exclusion_screening · proposed by agent:screener_

paper_id=4350 criteria=9

**Rationale:** Inherited from duplicate record 1711, same paper: Reinforcement of confirmation and anchoring bias is named only as one item in a list of patient-safety risks within a broader health-equity policy argument, without measurement.

### Paper 107 excluded at screening
_2026-08-29T23:15:38Z · exclusion_screening · proposed by agent:screener_

paper_id=107 criteria=

**Rationale:** Superseded: this record was collapsed into a title-identical duplicate and is no longer in the corpus.

### Paper 233 excluded at screening
_2026-08-29T23:15:38Z · exclusion_screening · proposed by agent:screener_

paper_id=233 criteria=

**Rationale:** Superseded: this record was collapsed into a title-identical duplicate and is no longer in the corpus.

### Paper 720 excluded at screening
_2026-08-29T23:15:38Z · exclusion_screening · proposed by agent:screener_

paper_id=720 criteria=

**Rationale:** Superseded: this record was collapsed into a title-identical duplicate and is no longer in the corpus.

### Paper 781 excluded at screening
_2026-08-29T23:15:38Z · exclusion_screening · proposed by agent:screener_

paper_id=781 criteria=

**Rationale:** Superseded: this record was collapsed into a title-identical duplicate and is no longer in the corpus.

### Paper 1233 excluded at screening
_2026-08-29T23:15:38Z · exclusion_screening · proposed by agent:screener_

paper_id=1233 criteria=

**Rationale:** Superseded: this record was collapsed into a title-identical duplicate and is no longer in the corpus.

### Paper 1300 excluded at screening
_2026-08-29T23:15:38Z · exclusion_screening · proposed by agent:screener_

paper_id=1300 criteria=

**Rationale:** Superseded: this record was collapsed into a title-identical duplicate and is no longer in the corpus.

### Paper 1711 excluded at screening
_2026-08-29T23:15:38Z · exclusion_screening · proposed by agent:screener_

paper_id=1711 criteria=

**Rationale:** Superseded: this record was collapsed into a title-identical duplicate and is no longer in the corpus.

### Paper 3630 excluded at screening
_2026-08-29T23:15:38Z · exclusion_screening · proposed by agent:screener_

paper_id=3630 criteria=

**Rationale:** Superseded: this record was collapsed into a title-identical duplicate and is no longer in the corpus.

### Paper 9079 excluded at screening
_2026-08-29T23:15:38Z · exclusion_screening · proposed by agent:screener_

paper_id=9079 criteria=

**Rationale:** Superseded: this record was collapsed into a title-identical duplicate and is no longer in the corpus.

### Paper 12685 excluded at screening
_2026-08-29T23:15:38Z · exclusion_screening · proposed by agent:screener_

paper_id=12685 criteria=

**Rationale:** Superseded: this record was collapsed into a title-identical duplicate and is no longer in the corpus.

## Exclusions during eligibility

### Paper 484 excluded at eligibility
_2026-08-30T01:39:53Z · exclusion_eligibility · proposed by agent:classifier_

paper_id=484 criteria=

**Rationale:** EL1: cognitive bias theory is used as a design tool to generate adversarial jailbreak-style prompts for a safety/ASR evaluation, not studied as a property of LLM behavior/judgment — a passing analogy rather than the object of study.

### Paper 682 excluded at eligibility
_2026-08-30T01:39:53Z · exclusion_eligibility · proposed by agent:classifier_

paper_id=682 criteria=

**Rationale:** EL1 cannot be confirmed — the abstract field contains no content beyond 'International audience'; there is no text evidence a bias construct is studied, only the title.

### Paper 727 excluded at eligibility
_2026-08-30T01:39:53Z · exclusion_eligibility · proposed by agent:classifier_

paper_id=727 criteria=

**Rationale:** EL1 fails: 'social cognitive bias' here denotes stereotype reinforcement, group preference and unequal representation — fairness/demographic bias, not a named decision-making cognitive-bias construct in this scheme's scope.

### Paper 1133 excluded at eligibility
_2026-08-30T01:39:53Z · exclusion_eligibility · proposed by agent:classifier_

paper_id=1133 criteria=

**Rationale:** EL1 fails: title asks about general (ir)rationality without naming any cognitive-bias construct or bias as a category, and the abstract is empty so this cannot be confirmed otherwise.

### Paper 1451 excluded at eligibility
_2026-08-30T01:39:53Z · exclusion_eligibility · proposed by agent:classifier_

paper_id=1451 criteria=

**Rationale:** EL1: 'simplicity effect' and 'relevance bias' are used only as design inspiration for a jailbreak-attack framework (ICRT); the object of study is jailbreak/attack success and safety-mechanism bypass, not the cognitive bias itself.

### Paper 2099 excluded at eligibility
_2026-08-30T01:39:53Z · exclusion_eligibility · proposed by agent:classifier_

paper_id=2099 criteria=

**Rationale:** EL1 fails: survey covers AI fairness/bias broadly (data, algorithmic, generative-AI stereotype bias) across healthcare, employment, criminal justice; 'human decision biases' is named once as a source category, not studied as a construct.

### Paper 2342 excluded at eligibility
_2026-08-30T01:39:53Z · exclusion_eligibility · proposed by agent:classifier_

paper_id=2342 criteria=

**Rationale:** EL1 fails: no specific cognitive-bias construct is named or operationalized -- 'biased' is used generically to describe AI advice quality/decision outcomes, not a defined bias measured in the model.

### Paper 2556 excluded at eligibility
_2026-08-30T01:39:53Z · exclusion_eligibility · proposed by agent:classifier_

paper_id=2556 criteria=

**Rationale:** EL1 fails: 'anchoring bias' appears only as one item in a qualitative list of seven recurring error types found in DeepSeek R1's medical reasoning; the paper's object of study is diagnostic accuracy/reasoning-pattern alignment with expert clinicians, not a cognitive-bias construct.

### Paper 2851 excluded at eligibility
_2026-08-30T01:39:53Z · exclusion_eligibility · proposed by agent:classifier_

paper_id=2851 criteria=

**Rationale:** EL1 fails: overconfidence is cited only as a cause of hallucinatory answers to unanswerable queries; the actual object of study is whether hidden states encode query answerability, not measurement of the overconfidence bias itself.

### Paper 2860 excluded at eligibility
_2026-08-30T01:39:53Z · exclusion_eligibility · proposed by agent:classifier_

paper_id=2860 criteria=

**Rationale:** EL1 fails: overconfidence is mentioned only in passing ('significant issues with overconfidence and factual hallucinations in models like Qwen-2-72b') alongside hallucination; the paper's actual object of study is AI-annotator scoring accuracy against human experts, not a defined measurement of overconfidence as a cognitive-bias construct.

### Paper 2907 excluded at eligibility
_2026-08-30T01:39:53Z · exclusion_eligibility · proposed by agent:classifier_

paper_id=2907 criteria=

**Rationale:** EL1 fails: the object of study is hallucination mitigation via finetuning; 'model overconfidence' is listed only as one cause among several, not an object of study.

### Paper 3055 excluded at eligibility
_2026-08-30T01:39:54Z · exclusion_eligibility · proposed by agent:classifier_

paper_id=3055 criteria=

**Rationale:** EL1 fails: title names 'cognitive and computational mechanisms' broadly, not a cognitive-bias construct or bias as a category, and the abstract is empty.

### Paper 3122 excluded at eligibility
_2026-08-30T01:39:54Z · exclusion_eligibility · proposed by agent:classifier_

paper_id=3122 criteria=

**Rationale:** EL2 fails: AI sycophancy is manipulated as a given independent variable ('AI companions with low sycophancy...') to measure human continuance intention and wellbeing outcomes, not measured, mitigated, or theorized as a bias construct in the model itself.

### Paper 3708 excluded at eligibility
_2026-08-30T01:39:54Z · exclusion_eligibility · proposed by agent:classifier_

paper_id=3708 criteria=

**Rationale:** EL1: verbosity bias is mentioned only as a limitation the new dynamic interview paradigm happens to address, not as the object of study — the paper's focus is a general LLM evaluation framework.

### Paper 5111 excluded at eligibility
_2026-08-30T01:39:54Z · exclusion_eligibility · proposed by agent:classifier_

paper_id=5111 criteria=

**Rationale:** EL2 fails: GPT-3's addition bias is a single supporting demonstration among five linguistic-corpus analyses; the paper's designed object of study is English word-statistics, not a measurement of an LLM's cognitive bias.

### Paper 7419 excluded at eligibility
_2026-08-30T01:39:55Z · exclusion_eligibility · proposed by agent:classifier_

paper_id=7419 criteria=

**Rationale:** EL1 fails: the paper's object of study is humor alignment benchmarking (CAH game play); 'systematic position biases' is offered as a one-sentence post-hoc explanation for an observed disagreement pattern, not a construct that is itself measured or studied.

### Paper 7805 excluded at eligibility
_2026-08-30T01:39:55Z · exclusion_eligibility · proposed by agent:classifier_

paper_id=7805 criteria=

**Rationale:** EL1 fails — anchoring and availability bias are invoked only as design metaphors for a jailbreak-prompt framework ('inspired by the anchoring effect'), not measured as properties of the LLM; the reported outcome is attack success rate (ASR), not bias.

### Paper 10902 excluded at eligibility
_2026-08-30T01:39:55Z · exclusion_eligibility · proposed by agent:classifier_

paper_id=10902 criteria=

**Rationale:** EL1 fails: sycophancy is mentioned only as one example of a misaligned behavior influenced by internal emotion representations ('preferences and its rate of exhibiting misaligned behaviours such as reward hacking, blackmail, and sycophancy'); the object of study is emotion representations, not a cognitive bias construct.

### Paper 11638 excluded at eligibility
_2026-08-30T01:39:55Z · exclusion_eligibility · proposed by agent:classifier_

paper_id=11638 criteria=

**Rationale:** EL1 fails: survey is about culture/value alignment and multi-agent cooperation; 'bounded rationality' is a passing mention, no named cognitive-bias construct is the object of study.

### Paper 12414 excluded at eligibility
_2026-08-30T01:39:55Z · exclusion_eligibility · proposed by agent:classifier_

paper_id=12414 criteria=

**Rationale:** EL1: position bias and self-preference are named only as background examples of 'systematic errors' motivating a general judge-calibration method (conformal Elo estimation); the paper measures aggregate judge-human Elo disagreement, not these bias constructs specifically — a passing analogy, not the object of study.

### Paper 12682 excluded at eligibility
_2026-08-30T01:39:55Z · exclusion_eligibility · proposed by agent:classifier_

paper_id=12682 criteria=

**Rationale:** EL1 fails: sycophancy is invoked only as a motivating analogy ('closely related to issues of LLM sycophancy') for a delegate-vs-trustee representation study; the object of study is policy-vote alignment, not a measured cognitive-bias construct.

### Paper 12715 excluded at eligibility
_2026-08-30T01:39:55Z · exclusion_eligibility · proposed by agent:classifier_

paper_id=12715 criteria=

**Rationale:** EL1 fails: status quo bias is named only as one incidental finding among 97 distinct decision factors in a study designed to test production theory, not as a designed object of study.

## Notes

### Workspace moved to local sqlite
_2026-08-29T19:34:57Z · note · proposed by user_

The protocol was first instantiated in the shared remote (Turso) workspace and committed at 19f7223 before any search ran. Identification writes one row per record, and every such write was a network round trip: the first search run took roughly nine minutes to store 100 records. The same protocol was re-instantiated verbatim from scripts/cogbias/00-protocol.sh into a local sqlite workspace, and all retrieval was re-run there from scratch. No screening or classification decision was carried across - none existed yet.

**Rationale:** The protocol script is the artefact, not the database row: re-running it reproduces the identical design, and the commit that predates every search is unchanged in git history. The corpus can be pushed back to the shared workspace with 'phd migrate' once the study is complete.

### 19 of 508 records screened on title alone
_2026-08-29T22:11:42Z · note · proposed by user_

Nineteen records reached screening with no usable abstract: seventeen empty, one containing only the HAL/OpenAlex placeholder 'International audience', one containing a single comma. Recovery was attempted by exact-title lookup against the arXiv API and found none of them; all nineteen are Semantic Scholar or OpenAlex records for journal or conference papers that are not on arXiv under any title. They are screened and classified on their titles, and counted. Separately, one record (3055, OpenAlex) carried another paper's abstract verbatim - arXiv's 'Towards Understanding Sycophancy in Language Models' under the unrelated title 'AI Supported Degradation of the Self Concept'. Its abstract was cleared, so it is also title-only.

**Rationale:** The number is small and stating it costs nothing; discovering it in review would cost a great deal. Two false starts are worth recording because both produced a plausible wrong answer: an early recovery run returned zero because it executed inside a throttle window it had itself caused, and a second returned zero because phd search wraps every arXiv query as all:(...), so a ti: field query never reaches arXiv as one and what comes back is a relevance ranking - asked for one of these titles it returned four particle-physics papers. Either result, taken at face value, would have been reported as 'nineteen abstracts are unrecoverable' when the tooling had not yet asked the question.

### No fragmentation count reported; bias:null carries the same fact reliably
_2026-08-29T23:37:42Z · note · proposed by user_

Classifiers reported omitting many named constructs with no value on the bias axis - style bias, ostrich effect, false consensus, commission bias, temporal bias, group attribution and others. An attempt to count them by mining the corpus for phrases of the form 'X bias', 'the Y effect', 'Z fallacy' was written and then deleted: after filtering, it returned 179 distinct strings of which essentially all were grammatical noise ('although overall bias', 'can reduce bias', 'across all biases'). It could not separate a named construct from a sentence fragment, and no threshold made it do so. The same fact is carried reliably by a number the pipeline already computes: the count of eligible papers assigned bias:null, meaning the scheme could not place any construct the paper named. That number is coder-judged, per-paper, and reproducible from the released data.

**Rationale:** A count nobody can reproduce is worse than no count. Reporting '179 distinct constructs' would have been a fabricated precision, and a reviewer re-running the miner would get a different number from a different regex. The bias:null count answers the same question - how much of this literature's vocabulary the axis fails to express - and is recomputable from the facet table.

### Four of five adjudicated inclusions were then excluded at eligibility
_2026-08-30T01:39:23Z · note · proposed by user_

Adjudication upheld the second screener on 5 records, moving them from exclude to include. At classification, 4 of those 5 failed EL1: 727 studies stereotype reinforcement and group representation, which is demographic rather than decision bias; 2099 is a broad AI-fairness survey naming human decision biases once as a source category; 2907 studies hallucination with model overconfidence listed as one cause among several; 11638 is a survey whose only bias mention is 'bounded rationality' in passing. The fifth, 1196, is eligible and coded philosophical / theory / conceptual_analysis with bias general_multiple. Net effect on the corpus: 336 included, 314 eligible.

**Rationale:** Worth recording because it locates the screening disagreement precisely. The second screener and the first agreed these papers were about cognitive bias in some sense; they disagreed about whether that sense was the one the study defines. The eligibility gate asks exactly that question with more of the text in view, and it put four of the five back where the first screener had them. That is the intended relationship between the two stages - screening errs toward inclusion by design, eligibility tightens - and it is evidence that the kappa of 0.338 reflects the two-pass guide being hard to apply at speed rather than a corpus admitting the wrong papers.


