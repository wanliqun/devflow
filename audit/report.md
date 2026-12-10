# Agent-facing text audit

## Inventory

`python audit/inventory_agent_text.py` inventories every Markdown file outside
`audit/`, including root entry points, baseline assets, templates, references,
examples, and review/spec records. It writes the per-file byte sizes and claim
rows to `inventory.md` and `inventory.json`.

The audit covers 40 Markdown files. Current filesystem bytes total 144,081.
The same files at `HEAD` total 151,803 bytes, a reduction of 7,722 bytes
(5.1%). The claim scan reports 901 non-heading, non-code claim lines. Its
three labels are deterministic lexical triage, not semantic proof. The rows
are the review index for deciding whether a claim is duplicate, enforceable, or
an irreducible judgment call.

No root `AGENTS.md`, `CLAUDE.md`, `.cursor/rules`, or `.cursor/skills` exists.
The repository contains `assets/baseline/AGENTS.md` and root `SKILL.md`.
Historical `review/**` files were inventoried and preserved as evidence
records. They were not treated as active instructions during pruning.

## Changes

- Shrunk `SKILL.md` from 3,691 to 1,841 bytes. It now routes intent and keeps
  only authorization, scope, reuse, and evidence rules that are not repository
  facts.
- Shrunk `assets/baseline/AGENTS.md` from 3,161 to 909 bytes. Repeated workflow
  detail moved out of the always-loaded project contract.
- Shrunk `README.md` from 5,283 to 1,809 bytes and corrected its statement
  about scripts. The repository now has audit scripts, but no target-project
  runtime, CLI, or state engine.
- Shrunk `references/initialize.md` from 3,890 to 2,195 bytes by retaining the
  initialization decisions and removing repeated workflow explanation.

The audit did not delete historical or template files. Mechanical prose was
replaced with checks where the repository has an observable contract.

## Executable enforcement

`audit/check_repo.py` checks Skill front matter, broken links in non-template
Markdown, and acceptance/plan/current table rows that combine a success status
with an unresolved status. `audit/test_check_repo.py` proves each check fails
on a violating fixture. Asset links are excluded because baseline and template
paths are intentionally copied into target projects and are not valid from
this repository's own directory.

The ablation probe and scanner are tested by
`audit/ablation/test_ablation.py`. The probe rejects application source files,
and the transcript scanner counts paths only inside tool-call payloads and
flags paths outside the run directory.

Run the checks with:

```text
python audit/inventory_agent_text.py
python audit/check_repo.py
python -m unittest discover -v
python audit/ablation/probe_task.py --self-test
```

## Blinded ablation status

The pre-registered plan is in `audit/ablation/PLAN.md`. It defines one fresh
initialization task, a ten-point artifact rubric, three replicates for each of
the full (A), domain-only (B), and minimal (C) instruction sets, transcript
leak checks, and this prune rule: keep a larger set only when its median beats
the smaller set by at least two points, all probes pass, and all three
replicates are complete. Ties keep the smaller set.

The local model launch was not completed. The external runner was rejected by
the local auto-review because it inherited credentials and a permission
bypass. A separate local Claude probe also returned API 404 for every tested
model name. Therefore there are no model transcripts, medians, probe rates, or
judge scores to report. `audit/ablation/scorecard.py` returns `unavailable`
when the nine-run manifest is absent. No text set was deleted as an outcome of
the ablation prune rule.

The planned model-open set is empty because no replicate transcript exists.
This means every source document has zero observed opens in the model-run
dataset. It does not imply that the documents are useless. It records that the
requested empirical comparison still needs an approved isolated runner and a
separate judge model.

The current result supports the structural reductions and checks above. It
does not support a claim that full, domain-only, or minimal instructions
produce better agent work.
