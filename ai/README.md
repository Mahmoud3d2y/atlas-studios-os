# AI

> **Purpose.** The execution layer of Atlas Studios: the AI workforce that applies the company's standards at every stage, and (planned) the versioned prompt library it runs on.
> **Owner.** CEO · **ID codes:** `AIS` (AI system documents), `AGT` (agent cards), `PRM` (prompts, planned) · Standard: [COM-003 Documentation Standard](../company/COM-003-documentation-standard.md) · Policy: [PRD-008 AI & Automation in Production](../production/PRD-008-ai-and-automation-in-production.md)

## What belongs here
- `AIS-NNN` documents: how the AI workforce operates.
- `agents/`: one card per agent (`AGT-NNN`).
- `prompts/` (planned): the prompt library in five layers (`core/`, `agents/`, one folder per department), each prompt versioned with owner, purpose, inputs, outputs, expected quality and revision history.
- The AI incident log (AIS-001 §10), when the first incident is recorded.

## What does not belong here
- AI policy and red lines (`production/PRD-008`).
- Agent outputs: they belong in the film's project folder.
- Credentials, API keys or confidential project material: never in this folder or any prompt.

## Documents
| ID | Title | Status |
|---|---|---|
| AIS-001 | [AI Workforce Operating Model](AIS-001-ai-workforce-operating-model.md): the 25 agents, authority, prompt architecture, orchestration, escalation, KPIs, scaling path | approved 1.0 |
| AGT-001 to AGT-025 | [Agent cards](agents/README.md) | approved 1.0 |

**Start here:** AIS-001, then the [agent index](agents/README.md).

*Update this index in the same commit as any document added, versioned or archived here.*
