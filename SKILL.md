---
name: research-documentation
description: Set up or maintain a research documentation system for a codebase and paper. Use when creating an AGENTS.md handoff, organizing research plans and decisions, recording or finding experiment runs and analyses, or tracing a manuscript claim, figure, or table to its evidence.
---

# Research Documentation

## Start from the project's entry points

Read the nearest applicable `AGENTS.md` and its linked entry page. Resolve repository and workspace roots separately in a multi-repo checkout. Use the destination project's record conventions and identifiers.

- **Research handoff, implementation, experiment, or conclusion change.** Open the research entry page for the current stage, follow its active plan and authoritative checklist, and read the relevant issues and stage notes. Read the record format and workflow before editing research records. Check the actual worktree when code provenance matters. Use the current plan to understand status and get execution scope from the user's request.
- **Evidence lookup.** Follow the relevant identifier from the index to the report, selected analysis, run manifest, and underlying metric or log as needed. Check its validation scope and whether it is the current analysis before citing it.
- **Manuscript work.** Start with the manuscript's `AGENTS.md` and entry page. Open the brief, outline, issue, or evidence row relevant to the task. For a technical claim or result, follow the evidence link into the research records and verify the source. For wording and layout, work from the relevant manuscript files.

## Keep one authoritative record for each kind of information

| Information | Where it is maintained |
| --- | --- |
| Active plan and record locations | Research catalog or index. The README presents the current entry points. |
| Task completion and acceptance evidence | Research checklist. |
| Methods, scientific conclusions, reusable experiment protocols, and research issues | Canonical research records, versioned with the research code or in the designated research repository. |
| Implementation behavior, configuration, and operation | Implementation documentation, linked from the research records as needed. |
| Actual execution and validation | Run and analysis manifests with their inputs, logs, and artifacts, in the designated output storage. |
| Which analysis to cite | Catalog analysis entry, with a link to its manifest. |
| Paper positioning, outline, writing decisions, and selected evidence | Manuscript workspace, linking to canonical research records. |

Use the evidence chain **paper claim or figure → experiment protocol and report → exact run → selected analysis → metric or artifact**. Preserve the versions that were actually used. Keep bulky data, machine-local paths, and generated outputs out of source history. Make navigation pages and cross-project links point back to their owners.

## Read further as the task requires

- [Set up or consolidate a workspace](references/workspace-setup.md) for directory layout, a short agent entry, and a minimal index.
- [Record or review an experiment](references/experiment-records.md) for the fields and decisions that preserve provenance across runs, analyses, and corrections.
- [Set up or maintain a manuscript workspace](references/manuscript-workspace.md) for writing records, figure sources, and claim-to-evidence links.

Update only the records whose content or status changed. When editing catalog data, refresh its generated indexes using the project's tools, then check the affected links and IDs. When editing manuscript sources or figures, use the project's normal build and inspect the affected output.
