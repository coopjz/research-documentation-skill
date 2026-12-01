"""Create a portable research record system in a destination workspace."""

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path
from urllib.parse import quote


ASSETS = Path(__file__).resolve().parents[1] / "assets"


def relative(target, base):
    return Path(os.path.relpath(target, base)).as_posix()


def link(label, target, base):
    return f"[{label}]({quote(relative(target, base))})"


def append_section(path, heading, body):
    previous = path.read_text(encoding="utf-8") if path.exists() else ""
    with path.open("a", encoding="utf-8") as stream:
        if previous and not previous.endswith("\n"):
            stream.write("\n")
        if previous:
            stream.write("\n")
        stream.write(f"## {heading}\n\n{body}\n")


def paper_workspace(paper, project, entry):
    paper.mkdir(parents=True, exist_ok=True)
    values = {"{{entry}}": quote(relative(entry, paper)), "{{project}}": project}
    had_readme = (paper / "README.md").exists()
    for template in (ASSETS / "paper").iterdir():
        destination = paper / template.name
        if destination.exists():
            continue
        content = template.read_text(encoding="utf-8")
        for key, value in values.items():
            content = content.replace(key, value)
        destination.write_text(content, encoding="utf-8")
    if had_readme:
        append_section(paper / "README.md", f"{project} research evidence",
                       "[Brief](PAPER_BRIEF.md) · [Outline](OUTLINE.md) · [Writing milestones](CHECKLIST.md) · "
                       "[Editorial issues](ISSUES.md) · [Related work](RELATED_WORK.md) · "
                       "[Manuscript evidence](EXPERIMENTS.md) · " + link("Research entry", entry, paper))
    for name in ("sections", "figures/src", "figures/export", "tables"):
        (paper / name).mkdir(parents=True, exist_ok=True)
    guide = ("Start with [the manuscript entry](README.md). For positioning, structure and milestones "
             "use the brief, outline and writing checklist linked there. For a technical claim or figure, "
             "follow [its evidence row](EXPERIMENTS.md) to " + link("the research entry", entry, paper)
             + " and the selected analysis. For wording or layout, open the affected manuscript source.")
    append_section(paper / "AGENTS.md", f"{project} manuscript", guide)


def add_handoffs(workspace, code, paper, research, project):
    entry = research / "README.md"
    for root in dict.fromkeys([workspace, code]):
        lines = ["For research and experiment work, open " + link("the research entry", entry, root)
                 + " and follow its current plan, acceptance checklist and relevant issues or notes. "
                 "Read the linked format and workflow before updating records."]
        if root == workspace and code != workspace:
            lines.insert(0, "Read " + link("the code repository instructions", code / "AGENTS.md", root) + ".")
        if paper is not None:
            if paper == root:
                lines.append("For manuscript work, see the manuscript section in this file.")
            else:
                lines.append("For manuscript work, start with " + link("the paper instructions", paper / "AGENTS.md", root) + ".")
        append_section(root / "AGENTS.md", f"{project} research", "\n\n".join(lines))


def ignore_outputs(workspace, output):
    owner = workspace
    for directory in [output.parent, *output.parent.parents]:
        if directory == workspace or (directory / ".git").exists():
            owner = directory
            break
    path = owner / ".gitignore"
    rule = "/" + relative(output, owner) + "/"
    previous = path.read_text(encoding="utf-8") if path.exists() else ""
    if rule not in previous.splitlines():
        with path.open("a", encoding="utf-8") as stream:
            if previous and not previous.endswith("\n"):
                stream.write("\n")
            stream.write(rule + "\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workspace", type=Path)
    parser.add_argument("slug", help="project directory name, e.g. sensor-fusion")
    parser.add_argument("--title", help="project name for readers (default: slug)")
    parser.add_argument("--code-root", default=".", help="relative to workspace")
    parser.add_argument("--research-root", help="default: CODE/report/SLUG")
    paper_options = parser.add_mutually_exclusive_group()
    paper_options.add_argument("--paper-root", help="default: papers/SLUG")
    paper_options.add_argument("--no-paper", action="store_true")
    parser.add_argument("--output-root", help="default: outputs/research/SLUG")
    args = parser.parse_args()
    if not re.fullmatch(r"[\w-]+", args.slug):
        parser.error("Use letters, numbers, underscores or hyphens for the project slug.")
    workspace = args.workspace.resolve()

    def destination(value):
        path = (workspace / value).resolve()
        if path != workspace and workspace not in path.parents:
            parser.error(f"Choose a path inside the workspace: {value}")
        return path

    code = destination(args.code_root)
    research = destination(args.research_root or code / "report" / args.slug)
    output = destination(args.output_root or Path("outputs/research") / args.slug)
    paper = None if args.no_paper else destination(args.paper_root or Path("papers") / args.slug)
    project = args.title or args.slug
    if research.exists() and any(research.iterdir()):
        parser.error(f"Existing research documents at {research}. Adopt them in place using the setup guide.")
    for root in filter(None, [code, research, paper]):
        if root == output or output in root.parents:
            parser.error("Keep sources and research documents outside the ignored output tree.")
    if research in output.parents or (paper and (research == paper or research in paper.parents)):
        parser.error("Choose separate directories for the research catalog, paper and generated evidence.")

    code.mkdir(parents=True, exist_ok=True)
    shutil.copytree(ASSETS / "research", research, dirs_exist_ok=True)
    for name in ("methods", "experiments", "issues", "decisions", "reviews", "notes"):
        (research / name).mkdir(exist_ok=True)
    catalog = {
        "project": project,
        "output_root": relative(output, research),
        "current": {"stage": "Planning. Define the research question and its acceptance evidence.",
                    "plan": "PLAN-001", "checklist": "CHECKLIST", "latest_experiment": None,
                    "priority_issues": [], "notes": []},
        "records": [
            {"id": "PLAN-001", "kind": "plan", "title": "Research plan", "path": "plans/PLAN-001.md"},
            {"id": "CHECKLIST", "kind": "checklist", "title": "Research milestones", "path": "plans/checklist.md"},
        ],
    }
    (research / "catalog.json").write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    subprocess.run([sys.executable, str(research / "records.py"), "index"], check=True)
    if paper is not None:
        paper_workspace(paper, project, research / "README.md")
    add_handoffs(workspace, code, paper, research, project)
    ignore_outputs(workspace, output)
    print(f"Research entry: {research / 'README.md'}")
    if paper is not None:
        print(f"Manuscript entry: {paper / 'README.md'}")
    print(f"Run artifacts: {output}")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as error:
        sys.exit(str(error))
