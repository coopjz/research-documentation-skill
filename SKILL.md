---
name: research-documentation
description: Set up, reproduce or maintain a SafeGVINS-style research documentation system in another project. Use for research handoffs, experiment/run/analysis records and manuscript claim-to-evidence tracking, including requests to 复刻研究记录系统 or 搭建实验与论文证据索引.
---

# Research documentation

## Set up or reproduce the system

Work in the **requested destination**. Locate the workspace, the code repository, existing research records, manuscript and output storage. Read applicable AGENTS.md files and current entry pages. A request to reproduce the SafeGVINS system calls for a working catalog, record tools, agent handoff and manuscript evidence map. The destination supplies the research facts.

- **New record system.** Run the bundled `scripts/init_workspace.py` by its path inside this skill. Pass the destination and a short project slug. Python 3.8+ is sufficient. The script installs a self-contained record tool in the destination. See [workspace setup](references/workspace-setup.md) for the command, defaults and split-repository layout.
- **Existing records.** Keep their canonical paths, IDs and tools. Follow the [adoption procedure](references/workspace-setup.md#adopt-existing-records) to fill the actual gaps. Use a Markdown-only index when the user requests a lightweight setup or the destination already maintains that convention and the request is routine maintenance.
- **Finish the handoff.** Populate the current stage, plan and checklist from the destination's actual brief or materials. Route readers to existing experiments and manuscript sources. Register older results as retrospective at their current paths. If the directory is empty, leave unknowns open and record the first real planning task. Refresh the entry page and try the route from the destination's AGENTS.md. A request to prepare records authorizes scaffolding; execute experiments when the task calls for them.

## Work in a configured project

| Task | Start here | Update when warranted |
| --- | --- | --- |
| Resume research or implementation | Research README → current plan → acceptance checklist → relevant issue or note | Record intermediate findings in notes, method changes in methods, and durable choices in decisions. At milestones, link the acceptance evidence from the checklist. |
| Record an experiment, retry or correction | [Experiment records](references/experiment-records.md) and the destination's FORMAT.md and WORKFLOW.md | EXP owns the question and protocol. RUN owns execution. ANL owns postprocessing. The catalog selects the analysis for citation. |
| Find a number or figure | Paper evidence row → EXP report → exact RUN → selected ANL → metric or artifact | Check the version, units, denominator and scientific scope before citing. |
| Write or edit the manuscript | Paper AGENTS.md and README → relevant brief, outline, source or evidence row | Follow [manuscript workspace](references/manuscript-workspace.md). For wording or layout, open the affected sources. For technical claims, follow the evidence. |

The research catalog owns current pointers and locations. The research checklist owns task completion. The paper owns editorial choices and links to selected evidence. Keep data and generated outputs in the designated artifact store. After changing a catalog, refresh its index and check affected IDs and links with its own tool.
