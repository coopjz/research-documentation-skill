# Record format

[Research entry](README.md) · [Daily workflow](WORKFLOW.md)

| Owner | Content |
| --- | --- |
| `catalog.json` | Current stage, plan, checklist, priority issues and notes. Each record has a unique ID, kind, title and path. Paths resolve from this directory. |
| `plans/`, `methods/`, `issues/`, `decisions/`, `notes/`, `reviews/` | Plans, acceptance checklist, models, investigations, durable decisions, intermediate observations and reviews. The checklist owns milestone completion. |
| `experiments/EXP-…/report.md` | Question, protocol, comparisons and interpretation, with IDs for the evidence used. |
| Output storage under `catalog.json → output_root` | One directory per EXP and RUN. Inputs, actual logs and raw artifacts live with the RUN. Each ANL has its own manifest and results under `analyses/`. |
| Paper evidence map (when present) | The exact EXP, RUN, ANL, metric or artifact adopted for each claim or figure, with its denominator and scope. |

Use `PLAN-001`, `METH-001`, `EXP-001`, `ISS-001`, `DEC-001` and `NOTE-YYYYMMDD-NNN` for durable records. Timestamped RUN and ANL identifiers use UTC. Register a dataset or review under a stable ID when it needs independent lookup. A record can list other IDs in `related`. Set `current.plan` when the active plan changes and retain the former record.

Run and analysis manifests own execution (planned/running/completed/failed), validation (not_run/passed/partial/failed, with the check applied), and scientific scope. The catalog alone owns analysis citation status (`candidate`, `authoritative`, `diagnostic_only`, `invalid`, `superseded`) and replacement links. List input and output files relative to the manifest's directory. For instance, an analysis of its parent run's observations can list `../../artifacts/observations.csv` in `inputs` and `metrics.json` in `outputs`. Record external dataset locations and versions in the protocol.

For each evaluation population in `metrics.json`, record its name, eligibility rule, time window, included count, excluded counts by reason, metric definition, value and units. A missing observation has an unknown value. Retain failed and retrospective evidence under its original identity and record only the provenance available.
