# 项目初始化与接入

目标是建立可独立使用的工程契约。初始化不等于产品设计或开发授权。

## 检查与提案

先检查实际项目根目录、README、适用的 `AGENTS.md`（包括上级和局部规则）、已有文档、
Git 状态、远程和工具链。保留未提交修改，不移动或删除文件，不在没有 Git 时假设远程存在。

按 [Workflow](../assets/baseline/workflow.md) 选择 Standard 或 Evolutionary。向用户说明
项目根目录、模式、将创建或修改的文件、已有资产、授权和未知项。得到模式与文件范围确认
后再写入。没有远程操作授权时不创建 PR、推送、合并或发布。

## 新项目

| 基线 | 默认目标 |
| --- | --- |
| [AGENTS](../assets/baseline/AGENTS.md) | `AGENTS.md` |
| [Workflow](../assets/baseline/workflow.md) | `docs/workflow.md` |
| [Writing Guide](../assets/baseline/doc-writing-guide.md) | `docs/doc-writing-guide.md` |
| [README 模板](../assets/templates/README.md) | `README.md` |
| [Current 模板](../assets/templates/current.md) | `docs/current.md` |

复制基线后只做确认过的项目定制，并说明差异。项目约定明确模式、技术环境、交付方式、
分支/commit/push/PR/merge/release 授权或待定状态。未知技术栈和命令标为未知，不编造。

不要为了目录齐全创建空的 Requirements、Blueprint、Roadmap、Architecture、Decisions、
Acceptance 或阶段目录。已有确认文档沿用原路径并建立导航。重要初始化决定写入真实 Decisions。

## 已有项目

对照三份基线，报告保留、补充、冲突和无需处理的内容。不要覆盖原有规则、分支策略或测试要求。
冲突由用户决定。没有 `Current` 时按实际现场创建或建议创建，有 `Current` 时沿用其路径。
不强制搬迁目录、改技术栈或批量重写历史文档。

## 完成检查

检查新增/修改文件、相对链接、模式、授权、版本来源和 `Current` 指向。确认未覆盖未授权内容，
报告真实 Git 状态、未决事项和下一步。只记录实际执行的检查，并给出一个可直接使用的短指令。
