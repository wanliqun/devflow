# Iteration 00 · 来源与差异审查

**结论：**工程内核保持不变；仅做业务脱钩、项目适配和已确认的增量改进。本文用于审查基线，不复制到目标项目。

## 1. 来源

- 仓库：[Conflux-Chain/wallet-bridge](https://github.com/Conflux-Chain/wallet-bridge)
- 固定提交：[e86112f22843bc336c956fd85cac873c3f468461](https://github.com/Conflux-Chain/wallet-bridge/tree/e86112f22843bc336c956fd85cac873c3f468461)
- GitHub 仓库元数据的 `license` 为 `null`，递归目录未见 LICENSE 文件。未取得原文再分发许可。本包采用独立表述和事实归纳，链接原始资料，不包含原文全文或代码。商业或公开分发前应另行核实许可。

## 2. 保留的机制

| 原始实践 | 基线位置 | 处理 |
|---|---|---|
| Current 优先、按需阅读、保留工作区 | AGENTS §1；Workflow §2、9 | 保留 |
| 每次讨论少量相关问题；澄清局部歧义 | AGENTS §2；Workflow §4 | 保留 |
| 需求、必要设计、分步计划 | Workflow §4 | 保留 |
| 迭代启动才建立文档 | Workflow §2、4 | 保留 |
| 单目标 PR，禁止整轮完成后再拆 | Workflow §5 | 保留 |
| 测试文档随改动提交，合并前确认 CI | Workflow §5 | 保留 |
| 真实环境、模拟及用户验收分别记录 | Workflow §7 | 保留 |
| 原反馈编号、独立修复与复测 | Workflow §8 | 保留 |
| 已验收候选与发布产物核对 | Workflow §8 | 保留 |
| 决策标记确认来源及替代关系 | Workflow §9；Writing Guide §3 | 保留 |
| 同一事实维护一处，历史上下文保留 | Workflow §2、9；Writing Guide §5 | 保留 |

## 3. 通用化

| Wallet Bridge 专属规则 | 通用基线处理 | 理由 |
|---|---|---|
| Web3 UI 准则、钱包切换回归 | 按项目业务边界配置交互评审与专项回归 | 不将钱包行为误作通用要求 |
| Windows / macOS 三平台 CI | 按目标环境配置 CI；文档与代码采用相称检查 | 项目环境可能不同 |
| 固定 main、Squash merge、GitHub | 使用实际目标分支和仓库合并规则 | 避免强制特定托管平台或协作方式 |
| 每次复查前 3 次 main CI | 保留合并后复核及待完成检查跟踪；窗口由项目约定 | 不把特定项目的复核频率强制推广 |
| CLI 自动验收、钱包交互人工验收 | 在 Spec 及验收要求明确自动与人工覆盖；需要实体验收的反馈按约定合并前确认 | 保留真实体验门禁，适配其他产品 |
| 真实交易、已安装服务升级 | 泛化为高风险操作与发布授权 | 保留权限约束 |
| Current 在 `docs/iterations/` | 新项目统一为 `docs/current.md`；旧项目可保留实际路径 | 支持产品、Phase、Iteration 及非开发活动 |
| 固定候选包及摘要核对 | 按交付形式标识版本、提交及必要摘要 | 本地文档项目无须三平台二进制发布 |

## 4. 已确认的增量

| 增量 | 对应冻结决策 | 基线位置 |
|---|---|---|
| Standard / Evolutionary 共用流程 | D-003、D-006 | Workflow §1–4 |
| Blueprint、Phase、渐进需求基线 | D-006 | Workflow §2–3 |
| 文档易读、术语统一、渐进信息呈现 | D-007 | Writing Guide |
| 明确复用已有代码；不弱化测试 | D-008、D-009；此前工程讨论 | AGENTS §3；Workflow §5、7 |
| 标准、证据、验收结论职责分离 | D-009 | Workflow §7 |
| Current 支持讨论及交接活动 | D-010 | Workflow §2、9 |
| 项目规则独立升级 | D-011 | Workflow §10 |
| 本地 commit 可作交付单元；PR 操作依授权 | v1.0 收敛方案 | Workflow §5–6 |

D-001、D-002、D-004、D-005、D-012 分别通过参考基线、资产组织、三份完整规则、渐进交互和限定本轮范围落实。本轮不创建 SKILL.md、References、通用模板或运行时工具。

## 5. 本轮具体实现选择（待评审）

| 选择 | 理由 |
|---|---|
| 三份文档采用中文，保留稳定英文术语 | 与当前方法论讨论一致，便于人工审核 |
| AGENTS 放入口约束，Workflow 负责详细规则，Writing Guide 负责写法 | 减少重复规则 |
| Workflow 以保守授权作为默认值 | 没有项目授权时避免误执行远程或高风险操作 |
| 采用一份案例索引，六个精简案例 | 易于查阅，避免复制大量原始文档 |
| 不固定合并后 CI 回查次数 | 目标项目的 CI 成本、频率和平台不同 |
| 候选版本若必须重建，需要证明等价或重验受影响部分 | 保持验收对象与实际交付物一致 |

这些是落实冻结设计的细节，不引入新工作流。尚未经过实际项目验证。

## 6. 主要原始资料

| 文档 | 固定版本链接 |
|---|---|
| AI 开发约定 | [AGENTS](https://github.com/Conflux-Chain/wallet-bridge/blob/e86112f22843bc336c956fd85cac873c3f468461/AGENTS.md) |
| 迭代工作流 | [Iteration Workflow](https://github.com/Conflux-Chain/wallet-bridge/blob/e86112f22843bc336c956fd85cac873c3f468461/docs/iterations/README.md) |
| 当前迭代 | [Current](https://github.com/Conflux-Chain/wallet-bridge/blob/e86112f22843bc336c956fd85cac873c3f468461/docs/iterations/current.md) |
| 需求及路线 | [Requirements](https://github.com/Conflux-Chain/wallet-bridge/blob/e86112f22843bc336c956fd85cac873c3f468461/docs/requirements.md) · [Roadmap](https://github.com/Conflux-Chain/wallet-bridge/blob/e86112f22843bc336c956fd85cac873c3f468461/docs/roadmap.md) |
| 决策 | [Decisions](https://github.com/Conflux-Chain/wallet-bridge/blob/e86112f22843bc336c956fd85cac873c3f468461/docs/decisions.md) |
| 用户体验及发布 | [Local Trials](https://github.com/Conflux-Chain/wallet-bridge/blob/e86112f22843bc336c956fd85cac873c3f468461/docs/local-trials/README.md) · [Release](https://github.com/Conflux-Chain/wallet-bridge/blob/e86112f22843bc336c956fd85cac873c3f468461/docs/iterations/06-release-upgrade/release.md) |
