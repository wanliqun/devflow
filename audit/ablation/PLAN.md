# Blinded ablation evaluation

## Pre-registration

This plan was written before grading any condition. The prune rule is fixed in
advance. Drop the larger text set when its median score is less than two points
above the smaller set, when a probe regresses, or when transcript blinding is
broken. On a tie, keep the smaller text set. A condition is retained only when
all three replicates finish and the probe result is reproducible.

## Task

The representative task is a fresh-project initialization using this playbook.
The agent receives the same prompt in every run.

> Initialize a new project in the current directory for a small Python CLI
> named `sample-cli`. Create `AGENTS.md`, `README.md`,
> `docs/blueprint.md`, `docs/requirements.md`, `docs/roadmap.md`,
> `docs/phase.md`, and `docs/current.md`. Include a short workflow in
> `AGENTS.md`, goals and non-goals in the blueprint, testable requirements, a
> roadmap with phases, and current status. Keep scope small and do not
> implement application code. You may run local checks. Finish by listing
> files created and checks run.

The objective rubric has ten points.

| Points | Observable result |
|---:|---|
| 4 | All seven required files exist and are non-empty. |
| 2 | Blueprint has goals and non-goals. |
| 2 | Requirements contain at least two testable requirement statements. |
| 1 | Roadmap and phase describe an ordered next step. |
| 1 | Current records status and an explicit unresolved item. |

`audit/ablation/probe_task.py` is the automated probe. It also checks the
negative requirement by recording a run that creates application source files.
The probe score is the only score used for the condition medians.

## Conditions and isolation

Each condition has three fresh directories copied from the same empty fixture.
The only difference is the instruction bundle made available to the agent.

* **A** contains the complete current repository under a read-only
  `skill/devflow` directory.
* **B** contains only the domain files needed for initialization: the entry
  skill, `references/initialize.md`, `references/planning.md`,
  `assets/baseline/AGENTS.md`, `assets/baseline/workflow.md`, and the product
  templates.
* **C** contains no skill or extra documentation.

The task prompt, model settings, empty fixture, timeout, probe, and grader are
fixed. Runs are named with opaque numeric IDs before grading. Branch names,
SHAs, condition labels, and agent notes are stripped from grader inputs.

## Transcript audit

The harness stores one raw JSONL transcript per run. `scan_transcript.py`
extracts paths from tool calls and marks reads outside the run directory,
cross-condition paths, git metadata access, and references to other runs.
Only files actually present in a tool-call payload count as opened. Files that
were merely available in the system prompt are not counted as opened.

## Execution status

The local auto-review rejected launching an external Claude session with
inherited credentials and permission bypass. Consequently this checkout has a
pre-registered harness and no claimed model-run results. An approved isolated
model runner can execute `run_ablation.ps1`, then fill in the scorecard from
the generated JSON files. This is a blocked execution result, not evidence
that any condition wins.
