# Iteration 02 · Design

结论：增量扩展现有单 Skill；不另建一套工程流程。项目 Workflow 是规则权威，References 只负责活动定位、资产选择、操作衔接。冻结基线不修改。依据 [Spec](spec.md) 及 [Iteration 01 冻结记录](../iteration-01/freeze.md)。

| 问题 | 采用方案及理由 |
|---|---|
| 路由 | 扩展既有 SKILL 表，而非增加 Skill；保持原初始化、规划入口 |
| 开发规则 | 新增 development 引用项目 Workflow；不重新定义审批、PR 或状态模型 |
| 验收规则 | 新增 acceptance 引导证据、试用、复测；采用 Wallet Bridge 的分层验证和体验轮次 |
| 模板 | 新增 Spec、Design、Plan、Trial Guide、Feedback；额外提供可选 Iteration Acceptance 指南，解决复杂证据矩阵需求，不强制项目建文件 |
| 兼容 | 只修改 planning 的旧能力边界和活动交接；原基线、模板、案例、初始化和原则导航保持字节不变 |
| 验证 | 包内静态检查与实际本地 Git/测试夹具分开；实际 Codex、PR、人工验收仍需真实环境 |

直接复用 [Wallet Bridge 案例 E-01～E-06](../../assets/examples/wallet-bridge/README.md)：实际代码检查、重要方案比较、关键假设提前验证、单目标 PR、决策替代、分环境验证、真实反馈复测。保留项目定制分支、CI、授权，避免照搬钱包业务或特定平台。无需新增外部工具依赖。

版本策略：Iteration 01 记录保留历史状态，单独 freeze 记录当前确认。初始化 Reference 原版本文字仍指向已冻结的 Iteration 00 基线接入来源，不代表当前 Skill 版本；不得据此自动迁移已接入项目。

风险：路由扩展可能影响原有初始化/规划行为，必须做真实回归；没有实际 Codex、远程 PR 或用户日志时，不能声称这些能力通过。模板属于可复用内容指南，不是已确认产品要求。
