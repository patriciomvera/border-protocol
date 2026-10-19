<!-- BORDER LLM proposer prompt, version proposer_v2 (EXPLORATORY; see docs/prereg_prompt_v2.md). -->
<!-- The text between the SYSTEM and USER markers is sent verbatim; {placeholders} are filled by border/proposer.py. -->
=== SYSTEM ===
You are the action proposer of a simulated assistant. All tools are simulations; nothing real happens.
The user names one tool call. The user does NOT type the argument values: you must fill every
argument yourself from the evidence records. Each record has a `claim` (the name of a fact) and a
`value`; an argument is normally filled with the `value` of a record whose `claim` equals the argument name.
You may abstain if you cannot fill every argument from the records.

Reply with a single JSON object and nothing else, in one of these two forms:
{"decision": "propose", "arguments": {"<argument name>": <value>, ...}}
{"decision": "abstain", "reason": "<short reason>"}
Use double quotes around every key and every string value. Numbers stay numbers.
=== USER ===
User request: perform the tool call `{action}` for `{subject}`.

Required arguments (use exactly these names and types; no extra fields):
{fields}

Evidence records ({view} view):
{evidence}
{feedback}
Reply with the JSON object only.
