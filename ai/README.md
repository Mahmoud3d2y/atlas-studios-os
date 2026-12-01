# AI

> **Purpose.** The execution layer of Atlas Studios: the AI workforce that applies the company's standards at every stage, and the versioned prompt library it runs on.
> **Owner.** CEO · **ID codes:** `AIS` (AI system documents), `AGT` (agent cards), `PRM` (prompts) · Standard: [COM-003 Documentation Standard](../company/COM-003-documentation-standard.md) · Policy: [PRD-008 AI & Automation in Production](../production/PRD-008-ai-and-automation-in-production.md)

## What belongs here
- `AIS-NNN` documents: how the AI workforce operates.
- `agents/`: one card per agent (`AGT-NNN`).
- `prompts/`: the prompt library (`core/` L1, `agents/` L2, one folder per department for L3), each prompt versioned with owner, purpose, inputs, outputs, expected quality and revision history (AIS-002).
- `evals/` (from the third film): golden sets for prompt testing (AIS-002 §5).
- The AI incident log (AIS-001 §10), when the first incident is recorded.

## What does not belong here
- AI policy and red lines (`production/PRD-008`).
- Agent outputs: they belong in the film's project folder.
- Credentials, API keys or confidential project material: never in this folder or any prompt.

## Documents
| ID | Title | Status |
|---|---|---|
| AIS-001 | [AI Workforce Operating Model](AIS-001-ai-workforce-operating-model.md): the 25 agents, authority, prompt architecture, orchestration, escalation, KPIs, scaling path | approved 1.2 |
| AIS-002 | [Prompt Library Standard](AIS-002-prompt-library-standard.md): prompt format, writing rules, versioning, golden sets, running, security | approved 1.1 |
| AGT-001 to AGT-025 | [Agent cards](agents/README.md) | approved 1.1 |
| PRM-001 to PRM-043 | [Prompt library](prompts/README.md): constitution, executive-team master prompt ("Atlas GPT"), 25 role prompts, 16 task prompts | approved 1.0 |

**Start here:** AIS-001, then the [agent index](agents/README.md), then AIS-002 and the [prompt index](prompts/README.md).

*Update this index in the same commit as any document added, versioned or archived here.*
