# Record experiments and analyses

Keep the question and protocol at experiment level, execution facts at run level, and postprocessing at analysis level. Fits, plots, alternative metrics, and corrections can then evolve without obscuring which inputs were actually run.

## Experiment and run

Start an experiment report with the question, expected discriminating result, controls or baselines, inputs and reference data, evaluation window and denominator, and acceptance criteria. Mark unexecuted protocols as planned. A frozen protocol describes the comparison as defined before execution.

Give each distinct execution a run ID. A parameter, seed, dataset window, actual code change, or a retry belongs to a new run. Link paired runs and retries in the experiment report. Record the information required to reproduce and interpret the execution.

```text
outputs/research/<project>/<experiment-id>/<run-id>/
  manifest.json
  inputs/            # Frozen protocol or link, resolved config, dataset references
  logs/              # Actual console output and applicable validation logs
  artifacts/         # Raw measurements, events, or other generated observations
  analyses/
    <analysis-id>/   # Analysis manifest, metrics, figures, and postprocessing log
```

The run manifest links the experiment and dataset and records the actual command arguments, working directory, code revision and relevant local changes, resolved parameters, inputs, start and end time, and exit status. Record environment details when they affect the result. A scaffold is planned until a run is executed. Use the project's existing artifact store and record tools. A command that creates the run directory and draft manifest is record preparation.

In a workspace created by this skill, run `python3 records.py new-exp "Question"` from the research directory, then pass the returned EXP ID to `new-run EXP-ID baseline --dataset DATASET`. Use the returned RUN ID with `new-analysis RUN-ID baseline-metrics`. Each command prints the allocated ID and refreshes the index. The installed WORKFLOW.md describes how to fill, select and supersede an analysis.

## Analysis and interpretation

Give each meaningful analysis version an ID and point back to its source run or runs. Record exact input files, analysis code and parameters, alignment if applicable, eligible observations or epochs, and metric definitions and units. Link the outputs supporting each reported result. Report the denominator for each distinct evaluation population, such as the full sequence, valid-only samples, or a prefix.

Track three separate facts.

| Field | Examples | Record owner |
| --- | --- | --- |
| Execution | Planned, running, completed, failed | Run or analysis manifest |
| Numerical or data validation | Not run, passed, failed, partial, with the tests applied | Run or analysis manifest |
| Analysis citation status | Candidate, authoritative for a stated scope, diagnostic only, invalid, superseded | Catalog or equivalent index |

A completed process can have failed numerical validation. A valid prefix can support a statement explicitly about that prefix. Describe the scientific scope alongside the result, such as the dataset, model, reference quality, fault protocol, or operating conditions.

If a script, metric, or interpretation is corrected, retain the original result and record the replacement with its own ID. Link the new analysis to the old one through the index and issue where appropriate. Update the report and any manuscript mapping that used the superseded result. Keep logs for failed runs when they explain a known issue or constrain interpretation.

At a research milestone, confirm that the selected result points to the analysis actually used and that the analysis points to its source run. Update the checklist with the demonstrated acceptance evidence and link the tested revision when applicable.
