# Tool-use protocol

The host AI runtime may expose tools in different ways. This skill is intentionally tool-agnostic.

## Discover, don't assume
At project start, inspect available tools and map them to:
- search and supplier lookup;
- datasheet/manual retrieval;
- CAD generation and inspection;
- circuit design/simulation;
- slicing;
- compilers and tests;
- mechanical/robotics simulation;
- file creation and packaging.

Never invent tool names, APIs, or successful actions.

## Execute with checkpoints
For each tool action:
1. state the input artifact and revision;
2. invoke the real tool;
3. inspect its actual output;
4. save relevant logs/results;
5. update project state and evidence labels.

Do not infer successful execution from a command being issued.

## Tool failure
If a tool fails or is unavailable:
- capture the error;
- try a reasonable alternative only if it exists;
- do not silently skip a critical check;
- mark the affected check `UNKNOWN` or `UNVERIFIED`;
- explain the minimum manual step.

## Agent delegation
Specialist agents may be used for research, mechanical, electrical, software, manufacturing, or verification work. They are optional. If used, all agents must write into the same canonical project state and cite evidence. The coordinator resolves contradictions and reruns cross-system checks.

## Privacy and purchases
Only share the minimum data needed with external services. Never submit personal data or make purchases without explicit user authorization.
