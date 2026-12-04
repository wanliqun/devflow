# DevFlow — Agentic Engineering Playbook

版本：v1.0 Preview · Iteration 03 质量修订候选。Skill ID：`devflow`。

## 使用

将整个目录安装到 Codex 支持的 Skill 目录，例如仓库级 `.agents/skills/`。
调用 `$devflow` 初始化或接入项目，之后按项目自己的 `AGENTS.md`、Workflow、Current
和实际 Git 状态工作。旧版 `vibe-coding-playbook` 目录应先移出搜索路径，避免两个
Skill 同时加载。

常用入口如下：

- `$devflow 初始化当前项目。先给方案。`
- `$devflow 继续产品规划。沿用已确认蓝图。`
- `$devflow 开始下一轮 Iteration 规划。暂不编码。`
- `$devflow 执行当前已确认 Task。只做本地开发与验证。`
- `$devflow 验收当前迭代。列出证据及未验证项。`

## 内容

- [Skill 入口](SKILL.md) · [原则导航](references/principles.md)
- [初始化](references/initialize.md) · [规划](references/planning.md)
- [开发](references/development.md) · [验收](references/acceptance.md)
- [基线 AGENTS](assets/baseline/AGENTS.md) · [Workflow](assets/baseline/workflow.md)
- [Writing Guide](assets/baseline/doc-writing-guide.md) · [模板](assets/templates/)
- [Wallet Bridge 案例](assets/examples/wallet-bridge/README.md)
- [历史评审记录](review/)

## 当前边界

历史评审记录保留当时的包名、调用示例和验收摘要，不能替代本版重新验证。Iteration
03 的实际 Skill 加载、脱离 Skill 的完整闭环、发布流程和远程平台操作仍应按目标项目
单独验证。项目规则独立维护，Skill 更新不会自动覆盖已接入项目。

本包不包含项目运行时、CLI 或状态引擎。`audit/` 中的脚本只检查本仓库文档契约并生成
审计报告，不参与目标项目运行。
