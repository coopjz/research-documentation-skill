import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from urllib.parse import unquote


INIT = Path(__file__).resolve().parents[1] / "scripts/init_workspace.py"


class WorkspaceTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.workspace = Path(temp.name) / "new project"

    def cli(self, script, *args, ok=True):
        result = subprocess.run([sys.executable, str(script), *args], text=True, capture_output=True)
        if ok:
            self.assertEqual(result.returncode, 0, result.stderr)
        else:
            self.assertNotEqual(result.returncode, 0)
        return result.stdout.strip() if ok else result.stderr

    def test_split_layout_and_adoption(self):
        code = self.workspace / "src/tracker"
        paper = self.workspace / "existing paper"
        for root in (self.workspace, code, paper):
            root.mkdir(parents=True, exist_ok=True)
            (root / "AGENTS.md").write_text("Existing routing.\n")
        (paper / "README.md").write_text("Read the existing draft.\n")
        (paper / "PAPER_BRIEF.md").write_text("Agreed contribution.\n")
        (self.workspace / ".gitignore").write_text("/private/")
        args = [str(self.workspace), "tracker", "--code-root", "src/tracker", "--paper-root", "existing paper"]
        self.cli(INIT, *args)

        research = code / "report/tracker"
        note = research / "notes/pilot.md"
        note.write_text("Pilot observations from the original log. Revision unknown.\n")
        register = ["register", "RETRO-001", "retrospective", "notes/pilot.md", "Original pilot"]
        self.cli(research / "records.py", *register)
        self.assertIn("already registered", self.cli(research / "records.py", *register, ok=False))
        for page in [root / "AGENTS.md" for root in (self.workspace, code, paper)] + [
                research / "README.md", paper / "EXPERIMENTS.md", paper / "README.md"]:
            for target in re.findall(r"\]\(([^)]+)\)", page.read_text()):
                self.assertTrue((page.parent / unquote(target)).is_file(), (page, target))

        self.assertIn("Existing routing.\n", (code / "AGENTS.md").read_text())
        self.assertTrue((paper / "README.md").read_text().startswith("Read the existing draft.\n"))
        self.assertEqual((paper / "PAPER_BRIEF.md").read_text(), "Agreed contribution.\n")
        self.assertEqual((self.workspace / ".gitignore").read_text().splitlines(),
                         ["/private/", "/outputs/research/tracker/"])
        before = (self.workspace / "AGENTS.md").read_text()
        self.assertIn("Existing research documents", self.cli(INIT, *args, ok=False))
        self.assertEqual((self.workspace / "AGENTS.md").read_text(), before)
        self.cli(research / "records.py", "check")

    def test_run_analysis_correction_and_source_only_checkout(self):
        self.cli(INIT, str(self.workspace), "trial", "--no-paper")
        self.assertFalse((self.workspace / "papers").exists())
        research = self.workspace / "report/trial"

        def record(*args, **kwargs):
            return self.cli(research / "records.py", *args, **kwargs)

        def lookup(identifier):
            return json.loads(record("show", identifier))

        exp = record("new-exp", "Timing comparison")
        run = record("new-run", exp, "baseline", "--dataset", "fixture")
        run_path = research / lookup(run)["path"]
        manifest = json.loads(run_path.read_text())
        self.assertEqual((manifest["execution_status"], manifest["exit_code"]), ("planned", None))
        raw = run_path.parent / "artifacts/observations.csv"
        raw.write_text("latency_ms\n2\n6\n")
        completed = dict(execution_status="completed", exit_code=0, argv=["measure", "fixture"],
                         cwd=".", started_at="2026-01-01T00:00:00Z", finished_at="2026-01-01T00:00:01Z")
        manifest.update(completed, artifacts=["artifacts/observations.csv"])
        run_path.write_text(json.dumps(manifest))
        retry = record("new-run", exp, "baseline", "--dataset", "fixture")
        self.assertNotEqual(retry, run)

        versions = []
        for value in (2, 4):
            analysis = record("new-analysis", run, "mean")
            versions.append(analysis)
            path = research / lookup(analysis)["path"]
            evidence = json.loads(path.read_text())
            self.assertEqual(evidence["source_run"], run)
            self.assertIn("selection requires", record("select", analysis, ok=False))
            self.assertEqual(lookup(analysis)["authority"], "candidate")
            metrics = path.parent / "metrics.json"
            values = json.loads(metrics.read_text())
            values["evaluation_sets"] = [dict(name="two frames", count=2, mean_ms=value)]
            metrics.write_text(json.dumps(values))
            evidence.update(completed, argv=["mean", "observations.csv"], validation_status="passed",
                            validation_scope="two fixture frames", scientific_scope="fixture only",
                            inputs=[os.path.relpath(raw, path.parent)], outputs=["metrics.json"])
            path.write_text(json.dumps(evidence))
            replaces = ["--supersedes", versions[0]] if len(versions) == 2 else []
            record("select", analysis, *replaces)
        old, current = versions
        self.assertEqual(lookup(current)["supersedes"], old)
        self.assertEqual(lookup(old)["authority"], "superseded")
        self.assertEqual(lookup(current)["authority"], "authoritative")
        self.assertIn(current, record("list", "authoritative"))
        self.assertTrue((research / lookup(old)["path"]).is_file())
        record("check", "--artifacts")
        raw.unlink()
        self.assertIn("missing output", record("check", "--artifacts", ok=False))
        shutil.rmtree(self.workspace / "outputs")
        record("check")
        self.assertEqual(lookup(current)["source_run"], run)


if __name__ == "__main__":
    unittest.main()
