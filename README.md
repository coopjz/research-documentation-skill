# Research Documentation Skill

A reusable workflow for research projects that maintain code, experiments, and a manuscript together. It gives new agents a short entry point and lets authors trace a claim or figure to the experiment, run, and analysis that produced it.

## Use in an agent

Copy the entire `research-documentation/` directory, including `references/`, into the skills directory used by your agent. In Codex, invoke `$research-documentation` from the research project's workspace. The skill uses the target project's tooling and works with plain Markdown when the project has no registry tooling.

Example prompts

- “Use this skill to set up a minimal documentation workspace for our repository and paper.”
- “Find the exact run and analysis behind this figure, and check the scope of the reported result.”
- “Record this retry and link its corrected analysis to the manuscript evidence table.”

The layout comes from a robotics research workspace with independent code and paper repositories, a canonical research index, and run artifacts stored outside Git. Project names, locations, and record conventions can be adapted to the destination.

[Skill instructions](SKILL.md) · [Workspace setup](references/workspace-setup.md) · [Experiment records](references/experiment-records.md) · [Manuscript workspace](references/manuscript-workspace.md)
