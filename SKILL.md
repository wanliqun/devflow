---
name: devflow
description: 面向 AI Agent 协作的软件工程实践。用于初始化或接入项目、规划迭代、按授权实施和验收；不用于普通问答或单纯代码解释。
---

# DevFlow

Use this skill when a project needs its working agreement, product documents,
iteration plan, implementation handoff, or acceptance record established.

## Route the request

1. Identify the target repository. Read its existing `AGENTS.md`, `README.md`,
   `Current`, Git status, and the files relevant to the requested activity.
2. Route by intent.

   | Intent | Reference |
   | --- | --- |
   | Initialize or adopt the playbook | [initialize](references/initialize.md) |
   | Product planning | [planning](references/planning.md) |
   | Iteration planning or development | [development](references/development.md) |
   | Verification, acceptance, or feedback | [acceptance](references/acceptance.md) |

3. Keep the requested scope and authorization explicit. A Current file,
   proposal, discussion, review, or read-only request does not grant write,
   Git, remote, release, or high-risk authorization.
4. Reuse the target project's rules and paths. Do not overwrite existing
   project decisions or create empty documents merely to complete a template.
5. Before handoff, inspect the actual files and checks. Report evidence,
   failures, unknowns, and one concrete next action. Do not describe an
   unrun check as verified.

## Assets

- [Baseline project rules](assets/baseline/AGENTS.md)
- [Baseline workflow](assets/baseline/workflow.md)
- [Writing guide](assets/baseline/doc-writing-guide.md)
- [Templates](assets/templates/)
- [Wallet Bridge examples](assets/examples/wallet-bridge/README.md)

Detailed operational rules stay in the baseline workflow and the on-demand
references so the entry point remains small.
