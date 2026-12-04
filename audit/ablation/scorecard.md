# Ablation scorecard

| Condition | Replicates | Median / 10 | Probe pass rate | Transcript leaks |
|---|---:|---:|---:|---:|
| A full current instructions | 0 / 3 | N/A | N/A | N/A |
| B domain-only instructions | 0 / 3 | N/A | N/A | N/A |
| C minimal root only | 0 / 3 | N/A | N/A | N/A |

No model runs are included. The local auto-review rejected launching an
external Claude session with inherited credentials and permission bypass. The
pre-registered prune rule therefore has no eligible comparison and no text set
is deleted on ablation evidence. Run `run_ablation.ps1` in an approved
isolated runner, then populate this table from each run's `probe.json` and
`transcript-audit.json`.
