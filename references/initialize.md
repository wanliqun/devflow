# 项目初始化与接入

目标：建立可独立使用的项目工程契约。初始化不等于产品设计或开发授权。

## 1. 检查与确认

先检查实际项目根目录、README、适用的 AGENTS（包括上级及局部规则）、已有文档、Git 状态、远程与工具链。没有 Git 时记录现状，不自动创建远程仓库。保留未提交修改；不移动或删除文件。

按 [Workflow](../assets/baseline/workflow.md) 第 1 节选择模式：目标和主要需求较明确用 Standard；长期开放式愿景、阶段演化用 Evolutionary。小项目沿用 Standard，可裁剪单次任务流程。不要以代码行数判断。

向用户给出简短初始化提案：项目根目录、模式及原因、创建/保留/修改的文件、已有产品资产、授权与未知事项。优先复用已知事实，不询问已经回答的问题。确认模式与文件改动范围后再写；用户明确授权且必要信息已确定时无需重复审批。没有远程操作授权就不创建 PR、推送、合并或发布。

## 2. 新项目：直接复用

| 来源 | 目标 |
|---|---|
| [AGENTS](../assets/baseline/AGENTS.md) | `AGENTS.md` |
| [Workflow](../assets/baseline/workflow.md) | `docs/workflow.md` |
| [Writing Guide](../assets/baseline/doc-writing-guide.md) | `docs/doc-writing-guide.md` |
| [README 模板](../assets/templates/README.md) | `README.md` |
| [Current 模板](../assets/templates/current.md) | `docs/current.md` |

先复制三个完整基线。AGENTS 与 Writing Guide 默认逐字保留；Workflow 保留原文件的来源基线版本说明，并按确认结果定制“项目约定”；不把 Skill 版本或接入时间当成来源基线版本。确有其他路径或业务约束时做最小补充并说明差异，不重写通用规则。

项目约定至少明确模式、已知技术环境、交付方式，以及本地分支、commit、push、PR、merge、release 的已确认授权或待定状态；未知权限不授予，无需为此阻塞初始化。未知技术栈、构建及测试命令标为尚未确定，不能编造。README 只导航实际文件，并保留简短 AI 协作说明。Current 记录产品规划活动（Standard 为 Requirements，Evolutionary 为 Blueprint）；目标文档存在时才链接，不存在时只记录下一步讨论主题，实际落盘后再补链接。

不自动建立空 Requirements、Blueprint、Roadmap、Architecture、Decisions、Acceptance 或阶段目录。若用户已有确认文档，保留原路径或经授权迁移，并建立导航。需要记录重要初始化决定时按 Decisions 模板创建真实记录。

## 3. 已有项目：增量合并

先把已有工程资产与三份基线对照，给出保留、补充、冲突、无需处理四类结论。说明目标路径和预计修改。不要覆盖原有 AGENTS、README 或工作流；保留项目特定规则、分支策略和测试要求。冲突由用户决定；未确认的冲突不写入项目。

没有 Current 时，依据实际现场创建或建议创建；有 Current 时按实际路径使用。基线中的链接适配已有目录。产品现状来自代码、测试、文档或用户确认；历史动机不明就标为未知。禁止为了采用 Playbook 强制搬迁目录、改技术栈或批量重写历史文档。

## 4. 完成检查

检查新增/修改文件、相对链接、模式、授权、版本来源及 Current 指向。确认未创建无用文档，未覆盖未授权内容。对比基线和项目定制差异，报告实际 Git 状态（无 Git 则说明）。只记录实际执行的检查。

初始化完成后汇报创建及保留的文件、必要定制、未决事项和下一步。按用户授权进入 [产品规划](planning.md)，不要直接开始编码。给出一个可直接使用的短指令；项目规则可独立运行，日常无需加载 Skill。
