# Maintain the manuscript workspace

`AGENTS.md` names the entry page and the route for writing, evidence lookup, and build verification. The README directs contributors to the relevant source and build command. If manuscript and code live in separate Git repositories, identify their roots.

| Location | Content and update trigger |
| --- | --- |
| `PAPER_BRIEF.md` | Topic, audience or venue, central claim, and agreed contributions. Update when positioning changes. |
| `OUTLINE.md` | Argument and section roles. Update when the structure changes. |
| `CHECKLIST.md` | Writing and submission milestones. Mark milestones from completed work. |
| `ISSUES.md` | Substantive writing questions and decisions. Record the resolution with its supporting link. Link research issues to their original records. |
| `EXPERIMENTS.md` | Mapping from paper claims, figures, and tables to selected research evidence. Update when the paper adopts or changes evidence. |
| `sections/`, `references.bib` | Manuscript text and verified bibliography. Preserve the existing format if the project uses a different layout. |
| `figures/src/`, `figures/export/`, `tables/` | Editable figure sources, exports used by the manuscript, and table inputs. |

Add an independently buildable technical appendix or derivation document if the main paper needs substantial compression. Share figures, notation, or bibliography when useful, and keep the source of each shared item clear.

## Map a claim to its actual evidence

Use a stable section, figure, or table label to identify the claim even after renumbering. Keep a row for each distinct result that can change independently.

| Paper location | Claim or metric | Experiment report | Actual run(s) | Selected analysis and value or plot | Scope |
| --- | --- | --- | --- | --- | --- |
| `fig:runtime` | Per-update processing latency | Link to experiment folder and protocol | Link to the measured run directories | Link to the analysis ID and plotted metrics | State the platform, evaluated window and denominator. |

Follow the chain before using a number or conclusion. The experiment report explains what the comparison tested. The run records what executed. The analysis defines the evaluated population and metric. Use relative links within a shared checkout, and keep stable IDs so readers can resolve evidence through the catalog when local artifacts are unavailable. When evidence has yet to be selected, record the evaluation plan as planned and connect it to the mapping when the result is adopted.

Keep the editable figure and its manuscript export together in the figure index. Link plots and tables to the analysis that produced them. When replacing a system figure, update the caption and nearby prose so the discussion follows the depicted data flow. Retain the stable LaTeX label when the figure keeps its role. Compile with the project's documented command and inspect the affected pages and references. Follow the project's collaboration instructions if a live editor is synchronized.
