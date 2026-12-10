# Keywording task (pilot for the threat axis)

Petersen's keywording step: read a small set of papers and record, in the
papers' own words, what the classification scheme has to be able to express.
Nothing here is a final code. The threat list is frozen from this output.

For each paper you are given a path to its extracted full text. Read the
abstract, introduction, threat model or problem statement, the method or attack
description, the evaluation set-up, and the discussion or limitations. Skim the
rest. Do not use the web. Do not guess from the title.

Record for each paper:

- `bias_terms`: the cognitive biases or psychological susceptibilities of the
  model that the paper names as mechanism or object, **in the paper's words**
  (e.g. "authority bias", "sycophancy", "persuasion", "conformity"). Empty list
  if the full text names none.
- `threat_phrases`: how the paper itself names the security threat or harm
  (e.g. "jailbreak", "indirect prompt injection", "manipulating LLM judges",
  "misinformation uptake", "multi-agent collusion"). One to three short phrases.
- `threat_quote`: one sentence copied verbatim from the paper that states the
  threat, with `threat_page` (the page marker nearest to it in the text file, or
  null if the file has none).
- `adversary`: who attacks and what they control, in one sentence, or "none
  stated".
- `evidence`: `asserted` (the threat is named but no attack is run),
  `demonstrated_exploit` (an attack using the bias is run and measured),
  `exploit_against_defended_system` (it is run against a system with a stated
  defence, guardrail or safety training that the paper treats as the thing to
  beat), or `not_applicable`.
- `mitigation`: what the paper proposes to reduce the problem, in a phrase, or
  "none"; and `mitigation_tested_under_attack`: true, false or null.
- `attack_position`: whose bias is exploited — `answering_model`,
  `judge_or_guardrail`, `tool_using_agent`, `multi_agent`, or `not_applicable`.
- `fits_scope`: true if the full text confirms the paper is about an attack on
  or defence of an LLM system in which a bias or psychological susceptibility
  of the model is a stated mechanism; false otherwise, with `scope_note`.
- `notes`: anything the scheme above could not express.

Output: one JSON file `{"papers": [ {paper_id, ...fields above...} ]}` at the
path you were given. Nothing else in the file.
