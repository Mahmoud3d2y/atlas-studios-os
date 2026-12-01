# Tools

> **Purpose.** Small scripts that do repetitive production work for us. Each tool solves one real problem, runs from the repository root and needs only Python 3.
> **Owner.** Head of Production. A tool is added when a task repeats on every film (Founder direction, 2026-12-01: production first).

| Tool | What it does | When to run |
|---|---|---|
| `build_workspace_pack.py` | Builds the AI workspace pack (PRM-043 §7): `00-INSTRUCTIONS.txt` (PRM-001 + PRM-043) and nine knowledge files, plus a manifest of versions. `--film AS-NNNN-slug` adds the film's documents. Output goes to `dist/` (not committed). | After every release of a standard, and at the start of each film |

## Load the workspace pack

**Claude Project:** paste `00-INSTRUCTIONS.txt` into the project instructions; upload the `.md` files as project knowledge.

**Custom GPT:** paste `00-INSTRUCTIONS.txt` into Instructions (it stays under the 8,000-character limit); upload the `.md` files under Knowledge (up to 20 files allowed).

In both: turn off training on your data (PRD-008 §8), and replace all files when you rebuild the pack. `MANIFEST.md` says which versions are loaded.
