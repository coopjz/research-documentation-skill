# Set up a research workspace

## Establish the entry points

Identify the repository that owns research records, the location of generated evidence, and the manuscript repository if there is one. Reuse the project's established directories and naming. For a new workspace, start with the parts the team will use.

```text
workspace/
  AGENTS.md
  code/                          # Code repository
    AGENTS.md
    docs/                        # Implementation and operation
    research/
      README.md                  # Current stage, active plan, task links
      catalog.json               # Stable IDs and relative locations, if useful
      FORMAT.md                  # Record ownership and field conventions
      WORKFLOW.md                # How to add, review, and update records
      plans/                     # Active plan and acceptance checklist
      methods/                   # Models and validated or candidate methods
      experiments/               # Protocols and results by experiment
      issues/                    # Reproduction, evidence, and closure criteria
      decisions/                 # Durable decisions and their rationale
      notes/                     # Intermediate work and diagnostic notes
  outputs/research/              # Runs and analyses, outside source history
  papers/
    project/                     # Manuscript with its own entry page
```

A small team can begin with a Markdown index, one plan, and one checklist. Add the machine-readable catalog and dedicated record families when multiple experiments, analyses, or agents need reliable lookup. Where the README is generated, edit the catalog and canonical records, then regenerate the relevant entry pages. Keep any workspace-level shortcut a simple link to the canonical entry.

Put task routing in the applicable `AGENTS.md`. Replace the paths in this example with links that resolve from that file.

```markdown
For research, implementation, or experiment work, read
[the research entry](code/research/README.md) and follow its current plan,
checklist, and relevant issues. Before changing research records, read the
format and workflow linked there.

For manuscript work, start with
[the manuscript guide](papers/project/AGENTS.md) and its README. Follow
the evidence links for the claims or results touched by the task.
```

If the workspace root and code repository have different instructions, include a path to the code repository's `AGENTS.md` in the research route. Make the README list the current stage and the small set of next reads. Keep historical plans linked from the index with their status.

## Track the minimum information that needs a durable identifier

Use stable identifiers for work that an agent or author will need to revisit. The names below are adaptable examples.

| Record | Identifier | Information worth preserving |
| --- | --- | --- |
| Plan / method | `PLAN-001` / `METH-001` | Scope, hypotheses or assumptions, intended behavior, validation, and current or superseded status. |
| Experiment / run / analysis | `EXP-001` / `RUN-…` / `ANL-…` | Protocol, actual execution, and result interpretation as separate records. |
| Issue | `ISS-001` | Observed behavior, exact reproduction or evidence, impact, and closure criteria. Link the accepted evidence when closing it. |
| Decision | `DEC-001` | Chosen policy, rationale, effects, and the record it supersedes when applicable. |
| Note | `NOTE-…` | Intermediate reasoning, failed attempts, or observations with their evidence. Link the formal record if the finding is adopted. |

Catalog entries can be as small as ID, type, title, and path, plus relationships or statuses the project actually queries. Use a consistent base for relative paths. In a multi-repo workspace, explicit prefixes such as `repo:` and `ws:` can distinguish research documents from local artifacts. A run's execution state belongs to its manifest. The checklist owns acceptance and completion.

## Consolidate an existing archive

Inventory existing entry pages, active plans, and experiment records before choosing the canonical paths. Keep durable links to existing artifacts. Where a record changes location, update its links and leave a pointer if others still use the original path. Mark older runs as retrospective with the provenance and validation actually recorded at the time. Use an issue or a superseding analysis when the interpretation changes.

Verify that a new contributor can follow `AGENTS.md` to the active plan and that a known experiment ID resolves to its evidence. At milestones, update the affected checklist and linked records with the supporting result. As part of the project's normal versioning workflow, keep documentation changes together with the code or evidence references they describe.
