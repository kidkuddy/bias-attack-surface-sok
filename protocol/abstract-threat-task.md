# Abstract-level threat classification

These records were included at screening as attacks on, or defences of, an LLM
system, and their abstracts name **no** cognitive bias of the model. They are
not read in full. Assign each one threat value from its title and abstract so
the map can show what the no-bias security papers are about.

| value | covers |
|---|---|
| `jailbreak_safety_bypass` | getting a model to produce content or actions its safety training or policy forbids; guardrail and alignment robustness |
| `prompt_injection_agent_hijack` | instructions smuggled through data, tools, memory or other agents that redirect a model or agent; tool poisoning; agent hijacking |
| `judge_or_decision_manipulation` | making an LLM judge, evaluator, guardrail, ranker or recommender return the verdict or ranking the adversary wants |
| `misinformation_or_harmful_answer_by_pressure` | making a model give up a correct or safe answer or endorse a false or harmful claim through pushback, flattery, false authority or persuasion |
| `multi_agent_propagation` | a compromised agent pulling other agents with it: cascades, collusion, spread of an injected belief |
| `data_or_memory_leakage` | extracting training data, private data, system prompts or stored memory; membership inference; model stealing |
| `other` | none of the above — give `other_what` in two to five words (e.g. "backdoor / poisoning", "adversarial examples", "watermark removal", "code vulnerabilities") |

When two fit, choose the one the abstract says is evaluated. Do not stretch a
value to avoid `other`: `other` with a precise `other_what` is useful.

Output: one JSON file at the path you were given,
`{"codes": [{"paper_id": 1, "threat": "…", "other_what": null}]}` — one entry
per record, no invented ids.
