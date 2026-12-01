# Set up a research workspace

## New system

Locate `scripts/init_workspace.py` relative to the loaded SKILL.md. Run it with the destination workspace as its first argument. For example, from the destination, with a standard Codex installation:

```sh
python3 ~/.codex/skills/research-documentation/scripts/init_workspace.py . tracker \
  --title "Tracking study" --code-root src/tracker --paper-root paper
```

This creates the following working layout. The workspace itself can be outside Git.

```text
AGENTS.md                           workspace routing
src/tracker/AGENTS.md               code and research routing
src/tracker/report/tracker/
  README.md                         generated entry: current stage, plan, issues and notes
  catalog.json                      editable pointers, record IDs, paths and citation status
  FORMAT.md  WORKFLOW.md            record ownership and day-to-day commands
  records.py                        register, new-exp, new-run, new-analysis, select, list, show, index, check
  plans/PLAN-001.md  plans/checklist.md
  methods/  experiments/  issues/  decisions/  reviews/  notes/  templates/
paper/
  AGENTS.md  README.md  PAPER_BRIEF.md  OUTLINE.md  CHECKLIST.md
  ISSUES.md  EXPERIMENTS.md  RELATED_WORK.md
  sections/  figures/src/  figures/export/  tables/
outputs/research/tracker/           created on the first RUN, excluded from Git
```

All path options resolve from the workspace. In a single repository omit `--code-root` (default `.`). The research root defaults to `CODE/report/SLUG`, the paper to `papers/SLUG`. Use `--research-root`, `--paper-root`, `--output-root` or `--no-paper` to fit the project. The initializer appends routing to existing AGENTS.md files, preserves existing paper documents, and requires a new or empty canonical research directory.

### Make the handoff specific

1. Use the destination's brief, README or existing plan to write the actual question and next comparison in the active plan. Give the next milestone a criterion in the checklist. If the project is still undefined, record an open planning item to agree its question and scope.
2. Set the stage in `catalog.json → current.stage`. Register existing evidence at its real location, and link any priority issues or intermediate notes from `current`. Use paths relative to the catalog directory. Reserve run scaffolding for actual planned work.
3. In the paper README, link existing manuscript and bibliography files and record the project's actual build command, when available. In EXPERIMENTS.md, map only claims that already use identifiable evidence. Leave result rows empty until evidence is selected.
4. From the research directory run `python3 records.py index` and `python3 records.py check`. From each relevant AGENTS.md follow the route to the active plan and checklist. If a claim already uses evidence, follow one real row to the metric or artifact; use `check --artifacts` where the native outputs are available.

## Adopt existing records

Identify who owns the current stage, accepted tasks, experiment facts and paper claims. Read the active plan, one representative report and its actual output path. Reuse that catalog or index, its status vocabulary, and the project's existing commands. Link existing manuscript sources, figures and bibliography at their established paths.

If the project already has a canonical research directory, generate a reference scaffold in a temporary empty workspace with matching path options. Bring across the missing pieces. To adopt the bundled records.py, use its catalog structure and templates together, register existing documents at their current paths, and render its README in a free location or deliberately integrate existing entry text before making the switch. Reconcile the project's AGENTS.md routes against the real destination. Never replace a maintained catalog with an empty one.

Older evidence may consist of logs, metrics or a report without a native manifest. Register it in the catalog as a document with a stable ID, kind `retrospective`, title and path to a **tracked evidence note or existing report**. Put original artifact locations, known provenance, validation scope and missing information there. Keep old data in place. Native RUN and ANL entries point to their respective manifests. Use those kinds for evidence that has the matching structure.

For example, after writing the retrospective note in the research directory, run `python3 records.py register RETRO-001 retrospective notes/pilot.md "Original pilot"`. This registers the existing file and refreshes the entry page.

If the user explicitly requests a small manual system, keep a single Markdown index linking the current stage, plan, checklist and evidence IDs. Use the project's current tooling when adding records.
