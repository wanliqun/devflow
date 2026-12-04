---
name: devflow
description: 面向 AI Agent 协作的软件工程实践（Agentic Engineering Playbook）。初始化新项目或接入已有项目，复用 Wallet Bridge 风格的 AGENTS、工程工作流和人类易读文档规范；逐步讨论 Blueprint、Requirements、Roadmap、Phase，按 Spec / Design / Plan 规划迭代并实施 Task / PR、评审、测试验收、体验反馈修复及上下文恢复。适用于 agentic engineering、spec-driven development 和工程化 vibe coding；不用于普通问答或单纯代码解释。
---

# DevFlow — Agentic Engineering Playbook

人类主导目标、关键决策和验收。AI 在明确授权内执行。不要把讨论请求视为写文件、开发或发布授权。

## 1. 定位当前工作

- 确认目标项目根目录，区分 Skill 自身目录与目标仓库。检查现有文件、Git 状态及已有工程规则；不修改用户原有工作。
- 已有项目先读适用的 `AGENTS.md`、README 和 Current（按实际路径）。只加载当前活动相关文档。已确认的内容不重复询问。
- 未初始化时不要假设文件存在。用户明确要求初始化或接入时，读取 [初始化流程](references/initialize.md)。

## 2. 按意图选择流程

| 当前意图 | 读取并执行 |
|---|---|
| 初始化新项目、接入老项目 | [初始化](references/initialize.md) |
| 产品目标、Blueprint、Requirements、Roadmap、Phase | [规划](references/planning.md) |
| 开始 Iteration、讨论 Spec / Design / Plan | [迭代规划](references/development.md#1-迭代规划) |
| 开发、修复、Task / PR、评审与合并 | [分步开发](references/development.md#2-分步开发与-pr) |
| 测试验收、体验候选、反馈修复、发布 | [验证与验收](references/acceptance.md) |
| 继续或恢复工作 | 按 Current 的活动及 Git 状态定位：初始化、[规划](references/planning.md#4-恢复与交接)、[开发恢复](references/development.md#3-恢复与交接)或[验收](references/acceptance.md)；核对有效授权，先报告冲突和阻塞 |

短指令按项目 Workflow 的意图路由处理，不扩大授权；无法核实授权时先安全只读检查。意图不明确时，先说明根据项目现场推断的下一步；只在影响决策时询问一个关键问题。用户要求只讨论时，不写文件。

## 3. 使用已有资产

- [基线目录](assets/baseline/) 包含完整规则。初始化必须从原文件复制或合并，不得仅凭本入口重写。基线中的 Workflow 与 Writing Guide 是工程流程和写作规则的权威来源。
- [模板目录](assets/templates/) 是内容指导，不是空文件生成清单。仅在当前活动需要时读取相应模板，移除作者指导和未填占位符。
- [实际案例](assets/examples/wallet-bridge/README.md) 按需参考，不复制钱包业务规则或原仓库文档全文。
- 已接入项目以其已确认的本地规则为准。Skill 更新不自动覆盖项目；发现冲突时提供差异并请求必要确认。

## 4. 交互与结束

每次聚焦 1～3 个相关问题：说明必要背景、选项、取舍和建议；区分事实、假设、提案与已确认决定。确认后在授权范围内持久化结果及理由。未决事项标注影响范围，不阻塞无关且已授权的工作。

结束时检查实际文件及链接；报告已完成、未完成、证据、限制和一个明确的下一步及可直接使用的简短指令。不要把静态检查说成实际运行验证。更新 Current 仅限获授权的项目修改。

当前发布阶段：v1.0 Preview · Iteration 03 质量修订候选，详见 [交付说明](README.md)。
