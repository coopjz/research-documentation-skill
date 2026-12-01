"""Manage the research catalog next to this file. Requires Python 3.8+."""

import argparse
import json
import os
import re
import sys
import tempfile
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote


ROOT = Path(__file__).resolve().parent
CATALOG = ROOT / "catalog.json"
AUTHORITIES = {"candidate", "authoritative", "diagnostic_only", "superseded", "invalid"}


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def write_text(path, content):
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent,
                                     delete=False) as stream:
        temporary = Path(stream.name)
        stream.write(content)
    try:
        os.replace(temporary, path)
    finally:
        if temporary.exists():
            temporary.unlink()


def write_json(path, data):
    write_text(path, json.dumps(data, ensure_ascii=False, indent=2) + "\n")


@contextmanager
def edit_catalog():
    lock = ROOT / ".catalog-edit"
    try:
        lock.mkdir()
    except FileExistsError:
        raise ValueError("Catalog edit in progress. Retry after the other writer finishes.")
    try:
        yield
    finally:
        lock.rmdir()


def by_id(catalog, identifier, kind=None):
    for record in catalog["records"]:
        if record["id"] == identifier:
            if kind and record["kind"] != kind:
                raise ValueError(f"{identifier} has kind {record['kind']}, expected {kind}")
            return record
    raise ValueError(f"Unknown record {identifier}")


def link(record):
    title = record["title"].replace("[", r"\[").replace("]", r"\]")
    return f"[{record['id']} · {title}]({quote(record['path'])})"


def index_text(catalog):
    current = catalog["current"]
    lines = [f"# {catalog['project']} research", "", current["stage"], "", "## Start here", ""]
    for field in ("plan", "checklist"):
        lines.append("- " + link(by_id(catalog, current[field])))
    if current.get("latest_experiment"):
        lines.append("- Latest experiment: " + link(by_id(catalog, current["latest_experiment"], "experiment")))
    for field in ("priority_issues", "notes"):
        for identifier in current[field]:
            lines.append("- " + link(by_id(catalog, identifier)))
    lines.extend(["", "[Record format](FORMAT.md) · [Workflow](WORKFLOW.md) · [Catalog](catalog.json)",
                  "", "Find runs and analyses with `python3 records.py list QUERY`. "
                  "Use `python3 records.py show ID` for the manifest path and citation status."])
    sections = {}
    for record in catalog["records"]:
        kind = record["kind"]
        if kind not in {"run", "analysis"}:
            sections.setdefault(kind, []).append("- " + link(record) +
                                                  (" — " + record["status"] if record.get("status") else ""))
    for kind, records in sections.items():
        lines.extend(["", "## " + kind.capitalize() + " records", "", *records])
    return "\n".join(lines) + "\n"


def check_manifest(record):
    path = ROOT / record["path"]
    manifest = read_json(path)
    parent = "experiment" if record["kind"] == "run" else "source_run"
    if manifest["id"] != record["id"] or manifest[parent] != record[parent]:
        raise ValueError(f"{record['id']}: manifest ID or parent differs from catalog")
    if manifest["execution_status"] == "planned" and manifest["validation_status"] != "not_run":
        raise ValueError(f"{record['id']}: planned execution cannot have a validation result")
    if manifest["execution_status"] == "completed":
        if (manifest["exit_code"] != 0 or not isinstance(manifest["argv"], list) or not manifest["argv"]
                or not all(manifest[key] for key in ("cwd", "started_at", "finished_at"))):
            raise ValueError(f"{record['id']}: completed execution needs actual argv, cwd, times and successful exit")
    outputs = manifest["artifacts" if record["kind"] == "run" else "outputs"]
    for output in outputs:
        if not (path.parent / output).is_file():
            raise ValueError(f"{record['id']}: missing output {output}")
    if record["kind"] == "analysis":
        for source in manifest["inputs"]:
            if not (path.parent / source).is_file():
                raise ValueError(f"{record['id']}: missing input {source}")
    if record.get("authority") == "authoritative":
        if (manifest["execution_status"] != "completed"
                or manifest["validation_status"] not in {"passed", "partial"}
                or not manifest["validation_scope"] or not manifest["scientific_scope"]
                or not manifest["inputs"] or not outputs):
            raise ValueError(f"{record['id']}: selection requires completed execution, a validation result, "
                             "validation and scientific scopes, and listed input and result files")
    return manifest


def check_source_run(catalog, analysis):
    source = by_id(catalog, analysis["source_run"], "run")
    if check_manifest(source)["execution_status"] == "planned":
        raise ValueError(f"{analysis['id']}: source run is still marked planned")


def check(catalog, artifacts=False):
    ids = set()
    for record in catalog["records"]:
        identifier = record["id"]
        if identifier in ids:
            raise ValueError(f"Duplicate ID {identifier}")
        ids.add(identifier)
        for related in record.get("related", []):
            by_id(catalog, related)
        kind = record["kind"]
        path = ROOT / record["path"]
        if kind not in {"run", "analysis"}:
            if not path.is_file():
                raise ValueError(f"{identifier}: missing record {path}")
            continue
        parent_key, parent_kind = ("experiment", "experiment") if kind == "run" else ("source_run", "run")
        by_id(catalog, record[parent_key], parent_kind)
        if kind == "analysis":
            if record["authority"] not in AUTHORITIES:
                raise ValueError(f"{identifier}: unknown citation status")
            if record.get("supersedes"):
                old = by_id(catalog, record["supersedes"], "analysis")
                if old["id"] == identifier or old["authority"] != "superseded":
                    raise ValueError(f"{identifier}: inconsistent supersedes link")
        if artifacts:
            check_manifest(record)
            if record.get("authority") == "authoritative":
                check_source_run(catalog, record)
    current = catalog["current"]
    by_id(catalog, current["plan"], "plan")
    by_id(catalog, current["checklist"], "checklist")
    for field, kind in (("priority_issues", "issue"), ("notes", "note")):
        for identifier in current[field]:
            by_id(catalog, identifier, kind)


def new_exp(catalog, title):
    numbers = [int(record["id"][4:]) for record in catalog["records"]
               if re.fullmatch(r"EXP-\d+", record["id"])]
    identifier = f"EXP-{max(numbers, default=0) + 1:03d}"
    report = ROOT / "experiments" / identifier / "report.md"
    template = (ROOT / "templates/experiment.md").read_text(encoding="utf-8")
    report.parent.mkdir(parents=True)
    write_text(report, template.replace("{{id}}", identifier).replace("{{title}}", title))
    return dict(id=identifier, kind="experiment", title=title, path=report.relative_to(ROOT).as_posix())


def register_document(catalog, args):
    if any(record["id"] == args.id for record in catalog["records"]):
        raise ValueError(f"ID already registered: {args.id}")
    path = ROOT / args.path
    if not path.is_file():
        raise ValueError(f"Missing document: {path}")
    return dict(id=args.id, kind=args.kind, title=args.title, path=Path(os.path.relpath(path, ROOT)).as_posix())


def new_manifest(catalog, args):
    run = args.command == "new-run"
    parent_kind, key = ("experiment", "experiment") if run else ("run", "source_run")
    parent = by_id(catalog, args.parent, parent_kind)
    if not re.fullmatch(r"[\w-]+", args.label):
        raise ValueError("Use letters, numbers, underscores or hyphens in the label.")
    now = datetime.now(timezone.utc)
    kind, prefix = ("run", "RUN") if run else ("analysis", "ANL")
    identifier = f"{prefix}-{now:%Y%m%dT%H%M%S%fZ}_{args.label}"
    if run:
        directory = ROOT / catalog["output_root"] / parent["id"] / identifier
    else:
        source = ROOT / parent["path"]
        if not source.is_file():
            raise ValueError(f"Source run manifest unavailable: {source}")
        directory = source.parent / "analyses" / identifier
    manifest = read_json(ROOT / "templates" / (kind + ".json"))
    manifest.update(id=identifier, created_at=now.isoformat(), **{key: parent["id"]})
    directory.mkdir(parents=True)
    if run:
        for name in ("inputs", "logs", "artifacts", "analyses"):
            (directory / name).mkdir()
        manifest["dataset"] = args.dataset
        protocol = read_json(ROOT / "templates/protocol.json")
        protocol["experiment_id"] = parent["id"]
        write_json(directory / "inputs/protocol.json", protocol)
    else:
        (directory / "logs").mkdir()
        metrics = read_json(ROOT / "templates/metrics.json")
        metrics.update(analysis=identifier, source_run=parent["id"])
        write_json(directory / "metrics.json", metrics)
    path = directory / "manifest.json"
    write_json(path, manifest)
    record = dict(id=identifier, kind=kind, title=args.label,
                  path=Path(os.path.relpath(path, ROOT)).as_posix(), **{key: parent["id"]})
    if not run:
        record["authority"] = "candidate"
    return record


def select(catalog, args):
    record = by_id(catalog, args.analysis, "analysis")
    if record["authority"] not in {"candidate", "authoritative"}:
        raise ValueError(f"{record['id']}: review its current citation status before selection")
    check_manifest(dict(record, authority="authoritative"))
    check_source_run(catalog, record)
    if args.supersedes:
        old = by_id(catalog, args.supersedes, "analysis")
        if old == record or record.get("supersedes", old["id"]) != old["id"]:
            raise ValueError("Choose a distinct analysis and preserve any existing replacement link.")
        old["authority"] = "superseded"
        record["supersedes"] = old["id"]
    record["authority"] = "authoritative"
    return record


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("list").add_argument("query", nargs="?", default="")
    commands.add_parser("show").add_argument("id")
    commands.add_parser("check").add_argument("--artifacts", action="store_true")
    commands.add_parser("index")
    commands.add_parser("new-exp").add_argument("title")
    cmd = commands.add_parser("register", help="register an existing document at its current path")
    cmd.add_argument("id")
    cmd.add_argument("kind", choices=["plan", "checklist", "experiment", "method", "issue", "decision",
                                     "note", "review", "dataset", "retrospective"])
    cmd.add_argument("path", help="document path relative to the research directory")
    cmd.add_argument("title")
    for name in ("new-run", "new-analysis"):
        cmd = commands.add_parser(name)
        cmd.add_argument("parent")
        cmd.add_argument("label")
        if name == "new-run":
            cmd.add_argument("--dataset")
    cmd = commands.add_parser("select")
    cmd.add_argument("analysis")
    cmd.add_argument("--supersedes")
    args = parser.parse_args()
    if args.command in {"list", "show", "check"}:
        catalog = read_json(CATALOG)
        if args.command == "list":
            for item in catalog["records"]:
                if args.query.casefold() in json.dumps(item, ensure_ascii=False).casefold():
                    print(item["id"], item["title"], item.get("authority", ""), sep="\t")
        elif args.command == "show":
            print(json.dumps(by_id(catalog, args.id), ensure_ascii=False, indent=2))
        else:
            check(catalog, args.artifacts)
            if (ROOT / "README.md").read_text(encoding="utf-8") != index_text(catalog):
                raise ValueError("README differs from catalog; run records.py index")
            print("Catalog and research index OK")
        return
    with edit_catalog():
        catalog = read_json(CATALOG)
        check(catalog)
        if args.command != "index":
            if args.command == "select":
                record = select(catalog, args)
            else:
                if args.command == "register":
                    record = register_document(catalog, args)
                elif args.command == "new-exp":
                    record = new_exp(catalog, args.title)
                    catalog["current"]["latest_experiment"] = record["id"]
                else:
                    record = new_manifest(catalog, args)
                catalog["records"].append(record)
            write_json(CATALOG, catalog)
            print(record["id"])
        write_text(ROOT / "README.md", index_text(catalog))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError) as error:
        sys.exit(str(error))
