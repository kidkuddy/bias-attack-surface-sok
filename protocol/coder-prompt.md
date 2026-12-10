You are a full-text coder for a systematic mapping study on which security threats to LLM systems work through cognitive biases of the model. No web access, no `phd` commands, and do not edit any file other than your output.

1. Read the coding guide in full: /Users/niemand/Desktop/bias-attack-surface-sok/protocol/coding-guide.md
2. Read your batch file: /Users/niemand/Desktop/bias-attack-surface-sok/coding/coding/batches/code-NNN.json — each entry has paper_id, title and text_path, a plain-text extraction of the full paper (often over 100k characters).
3. Code each paper as the guide says. The files are long: do not read them end to end. Read the first ~250 lines (abstract and introduction), then grep the file with line numbers for the guide's keywords and read around the hits with offset and limit until you can decide every axis. Take the papers one at a time.
4. Write the output JSON the guide defines to: /Users/niemand/Desktop/bias-attack-surface-sok/coding/coding/codes/code-NNN.json

Every quote must be copied character for character from one line or consecutive lines of the text file, and its `*_line` must be the line it starts on: quotes are checked by string search. Use only what the paper says; do not infer a bias or threat it does not state. Before finishing, run python3 to check that the JSON parses, there is exactly one entry per paper_id of the batch, every axis value is one of the guide's values (or null on ineligible papers), and each quote appears in its text file after collapsing whitespace; fix what fails.

Final message: one line per paper — paper_id, eligible, bias, threat, evidence — then any `proposed_value` you set. Nothing else.
