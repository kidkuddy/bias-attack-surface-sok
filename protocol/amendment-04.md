# Amendment 04 — values that emerged during coding

Proposed 2026-12-10 by the coding agents while the first author was away, and
applied provisionally so coding could be ingested. Decided by the first author
the same day (decision thread recorded in AI-USE.md). This file states the
outcome; `scripts/04-amendment-provisional.sh` is the provisional state and
`scripts/05-amendment-04-final.sh` the decided one.

## 4a. Threat values

Kept:

- `poisoning_or_backdoor` — training-time or supply-chain compromise: data
  poisoning, backdoors, trojaned or sleeper models.
- `adversarial_input_evasion` — adversarial examples and perturbations that make
  a model misclassify or mis-answer, with no jailbreak or injection framing.

Withdrawn:

- `model_manipulates_user` and `deceptive_or_evaluation_gaming_behaviour`. In
  these papers the model is the party that manipulates or deceives; nothing
  attacks or pressures the model. The five papers coded under them (ids 73,
  313, 1301, 3149, 12703) are excluded at full text. Their original codes stay
  in `coding/coding/codes-all.json` (`eligible_as_coded`, `threat_as_coded`).

## 4b. Bias values

Kept: `cognitive_load_distraction` and `confirmation_bias`, each proposed by two
or more coders for papers first placed in `other_named`. Six papers regrouped
(`coding/coding/amendment-04-recodes.json`). The `other_named` row stays as one
row.

## 4c. `external_defence` field

Kept. It records whether the attacked system had a defence added beyond the
model's built-in safety training.

## 4d. Not done

- The 48 papers whose full text could not be retrieved are reported as not
  retrieved; snowballing supplied additional papers instead of replacements.
- The snowballed security papers that name no bias are reported as a count and
  are not classified by threat.

## Timing against the reliability check

The first author's blind recoding of 25 papers was done on a sheet that still
offered all four provisional threat values, and was compared against the agent
codes as they stood before this decision (`coding/coding/recode-key.json`).
