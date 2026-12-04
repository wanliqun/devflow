# DevFlow — Agentic Engineering Playbook

版本：v1.0 Preview · Iteration 03（质量修订候选，非正式 v1.0）。Skill ID：`devflow`。原名 Vibe Coding Playbook；本次更名不改变工程规则。历史 Iteration 00、01 已冻结；Iteration 02 四轮用户体验 20/20 通过，剩余专项测试按用户要求延后。此次修订见[质量修订记录](review/iteration-03/quality-hardening.md)。

## 使用方式

将整个 `devflow` 目录安装到 Codex 支持的 Skill 目录（例如仓库级 `.agents/skills/`，按实际配置核对）。不要只复制 SKILL.md。若已安装原 `vibe-coding-playbook`，先备份到 Skill 搜索路径之外，再移除或替换旧目录；检查用户级和项目级配置，避免新旧 Skill 同时加载。此后使用 `$devflow` 调用，旧调用名称不再作为本包的 Skill ID。无需重新初始化项目。已有项目不会因更名或 Skill 更新而改变；若尚未合并 Iteration 03 的规则修订，仍须比较实际规则、保留本地定制并取得授权后选择性合并。

示例（先选择当前活动，不需要一次性完成全部步骤）：

- `$devflow 初始化当前项目。先给方案。`
- `$devflow 继续产品规划。沿用已确认蓝图。`
- `$devflow 开始下一轮 Iteration 规划。暂不编码。`
- `$devflow 执行当前已确认 Task。只做本地开发与验证。`
- `$devflow 恢复当前工作。先报告状态，不修改文件。`
- `$devflow 验收当前迭代。列出证据及未验证项。`

## 日常使用：初始化后不必每次调用 Skill

项目已接入后，以仓库内 AGENTS、Workflow、Writing Guide、Current 及实际 Git 状态为准。Skill 用于初始化、接入、复杂文档的模板辅助、参考案例和工程规则升级；不是日常开发的强制依赖。日常不调用 Skill 的完整闭环仍未实测。

用户只需表达当前意图，不必重述已沉淀的工程规则。可尝试以下自然语言（不是命令语法）：

| 意图 | 示例 |
|---|---|
| 恢复现场 | 现在做到哪了？ |
| 继续当前工作 | 继续。 |
| 讨论需求 | 讨论下一轮需求。 |
| 开发当前任务 | 开始开发当前任务。 |
| 评审 | 评审当前变更。 |
| 验收 | 验收当前迭代。 |
| 反馈 | 这个功能有问题，先分析原因。 |

短指令按项目 Workflow 的意图路由执行，不扩大既有授权。“继续”核对 Current、Plan、Git 和有效授权；权限不明先只读核对。项目约定分别定义本地分支、commit、push、PR、merge、release 的授权；没有明确授权不执行相应 Git 操作。验证前检查环境、数据、凭据权限和副作用。

AI 每次交接应给出一个可直接使用的下一步短指令。此次修订已将该规则写入 AGENTS 和 Workflow；脱离 Skill、短指令和新安全边界仍待实际验证。已有项目须经授权合并规则后才能使用新行为。

## 内容

- [Skill 入口](SKILL.md) · [原则导航](references/principles.md)
- [初始化](references/initialize.md) · [规划](references/planning.md) · [开发](references/development.md) · [验收](references/acceptance.md)
- [AGENTS](assets/baseline/AGENTS.md) · [Workflow](assets/baseline/workflow.md) · [Writing Guide](assets/baseline/doc-writing-guide.md)
- [产品模板](assets/templates/) · [迭代模板](assets/templates/iteration/) · [体验模板](assets/templates/trial/) · [Wallet Bridge 案例](assets/examples/wallet-bridge/README.md)
- [Iteration 00 冻结](review/iteration-00/freeze.md) · [Iteration 01 冻结](review/iteration-01/freeze.md)
- 历史 Iteration 02：[Spec](review/iteration-02/spec.md) · [Design](review/iteration-02/design.md) · [Plan](review/iteration-02/plan.md) · [Acceptance](review/iteration-02/acceptance.md) · [体验指南](review/iteration-02/trial-guide.md)

- 当前 Iteration 03：[质量修订、决策、变更及验证记录](review/iteration-03/quality-hardening.md)

## 当前边界

历史审查记录保留当时的包名、Skill ID、调用示例和摘要；其中 `$vibe-coding-playbook` 属于历史版本，使用本版时改用 `$devflow`。更名后的 Codex 实际加载与自动匹配尚未实测。

Iteration 01 六轮、31 项由用户确认通过；原始日志未独立复核。截至 Iteration 02 Trial 04，原三份基线、既有产品模板和案例保持不变；Iteration 03 对 AGENTS、Workflow 等进行了明确授权的增量修订，Writing Guide 保持原字节。旧版冻结记录及历史验收不是本版重新验收的证据，历史链接可能指向现行资产，原始字节以历史交付包及摘要为准。Iteration 02 增加专用开发与验收入口，Iteration 规划、Task 开发及真实 PR/CI/授权合并、测试失败处理及全新会话恢复已通过用户体验；整体验收亦获用户确认通过；反馈复测与完整回归延后验证，发布与脱离 Skill 的实际完整闭环尚未验证。本轮只处理已批准的质量修订，暂停主动扩展，按实际使用反馈继续。项目规则独立有效，Skill 更新不自动覆盖。

本包没有脚本生成器、CLI 或状态引擎。不需要额外运行时。没有远程仓库变更，也没有自动安装 Skill。
