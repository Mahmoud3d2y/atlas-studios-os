#!/usr/bin/env python3
"""Build the Atlas AI workspace pack (PRM-043 §7).

Creates a folder you can load into a Claude Project or a custom GPT in one step:
  00-INSTRUCTIONS.txt   PRM-001 prompt, then PRM-043 prompt (paste into the instructions field)
  01-...md to 10-...md  knowledge files, one per group, each a bundle of the latest documents
  MANIFEST.md           commit, date and the version of every document inside

Usage:
  python3 tools/build_workspace_pack.py [--film AS-0001-pablo-aimar] [--out dist/workspace-pack]

--film adds the film's own documents (projects/<film>/, all subfolders) as an extra knowledge file.
Run it from the repository root after every release, and replace the files in the workspace.
"""
import argparse
import datetime
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

# Groups follow PRM-043 §7. IDs are resolved to files, so renamed slugs keep working.
GROUPS = [
    ("01-company", "Company", ["COM-001", "COM-009", "COM-011"]),
    ("02-pipeline", "Pipeline", ["PRD-001", "PRD-006", "PRD-002", "PRD-008"]),
    ("03-truth", "Truth", ["RES-001", "RES-002", "RES-005", "RES-006", "RES-007"]),
    ("04-story", "Story", ["STY-002", "STY-003", "STY-005"]),
    ("05-look", "Look", ["BRD-002", "BRD-004", "BRD-005", "BRD-006", "BRD-007"]),
    ("06-rights", "Rights", ["LGL-001"]),
    ("07-ai", "AI workforce", ["AIS-001", "ai/agents/README.md", "AIS-002", "ai/prompts/README.md"]),
    ("08-templates", "Templates and checklists", ["templates/README.md", "templates/documents/*.md", "templates/checklists/*.md"]),
    ("09-knowledge", "Football knowledge base", ["KNW-001", "knowledge/*/*.md"]),
]


def find_id(doc_id):
    hits = [p for p in ROOT.rglob(f"{doc_id}-*.md")
            if ".git" not in p.parts and "archive" not in p.parts and "dist" not in p.parts]
    if len(hits) != 1:
        sys.exit(f"error: {doc_id} matched {len(hits)} files")
    return hits[0]


def resolve(item):
    if re.fullmatch(r"[A-Z]{3}-\d{3}", item):
        return [find_id(item)]
    return sorted(ROOT.glob(item)) if "*" in item else [ROOT / item]


def version_of(text):
    m = re.search(r"^version:\s*(\S+)", text, re.M)
    return m.group(1) if m else "-"


def prompt_block(path):
    text = path.read_text(encoding="utf-8")
    m = re.search(r"^## 5\. Prompt\s*\n+```text\n(.*?)\n```", text, re.S | re.M)
    if not m:
        sys.exit(f"error: no prompt block in {path}")
    return m.group(1).strip(), version_of(text)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--film", help="project folder name, e.g. AS-0001-pablo-aimar")
    ap.add_argument("--out", default=str(ROOT / "dist" / "workspace-pack"))
    args = ap.parse_args()

    out = pathlib.Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    for old in out.glob("*"):
        if old.is_file():
            old.unlink()

    commit = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "--short", "HEAD"],
                            capture_output=True, text=True).stdout.strip() or "unknown"
    today = datetime.date.today().isoformat()
    stamp = f"Atlas workspace pack, built {today} from commit {commit}."

    prm1, v1 = prompt_block(find_id("PRM-001"))
    prm43, v43 = prompt_block(find_id("PRM-043"))
    (out / "00-INSTRUCTIONS.txt").write_text(
        f"{prm1}\n\n---\n\n{prm43}\n\n---\n{stamp} Knowledge files 01-10 hold the documents cited above.\n",
        encoding="utf-8")

    groups = list(GROUPS)
    if args.film:
        film = ROOT / "projects" / args.film
        if not film.is_dir():
            sys.exit(f"error: {film} not found")
        groups.append(("10-film-" + args.film, f"Film {args.film}",
                       [str(p.relative_to(ROOT)) for p in sorted(film.rglob("*.md"))]))

    manifest = [f"# Workspace pack manifest\n\n{stamp}\n",
                f"- 00-INSTRUCTIONS.txt: PRM-001 v{v1} + PRM-043 v{v43}\n"]
    for fname, title, items in groups:
        files = [p for item in items for p in resolve(item)]
        parts, rows = [], []
        for p in files:
            text = p.read_text(encoding="utf-8")
            rel = p.relative_to(ROOT)
            rows.append(f"{rel} (v{version_of(text)})")
            parts.append(f"\n\n<!-- ===== FILE: {rel} ===== -->\n\n{text}")
        header = f"# Atlas knowledge file: {title}\n\n{stamp}\nContains: " + "; ".join(rows) + "\n"
        (out / f"{fname}.md").write_text(header + "".join(parts), encoding="utf-8")
        manifest.append(f"- {fname}.md: " + "; ".join(rows) + "\n")

    (out / "MANIFEST.md").write_text("".join(manifest), encoding="utf-8")
    total = sum(f.stat().st_size for f in out.iterdir())
    print(f"{len(list(out.iterdir()))} files, {total // 1024} KB -> {out}")


if __name__ == "__main__":
    main()
