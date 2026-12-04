# Wallet Bridge 工程实践案例

这些案例是对真实工程记录的独立归纳，不是原文副本，也不是需要照搬的业务设计。

参考提交：[e86112f22843bc336c956fd85cac873c3f468461](https://github.com/Conflux-Chain/wallet-bridge/tree/e86112f22843bc336c956fd85cac873c3f468461)。以下测试和用户确认均为仓库记录的事实，未在本轮重新执行。

## E-01 · Foundation：重要设计先比较

**背景：**首版需交付可独立运行的 CLI、服务和浏览器页面。运行环境及分发要求影响技术选型。

**做法：**比较 Go + TypeScript、全 TypeScript、Rust + TypeScript。用户确认第一种方案。具体依赖版本及打包兼容性留待实现时验证。

**复用规则：**重大技术选型要有约束、候选方案、取舍和确认记录。已选技术方向不等于兼容性已验证。

来源：[Foundation Design §1](https://github.com/Conflux-Chain/wallet-bridge/blob/e86112f22843bc336c956fd85cac873c3f468461/docs/iterations/00-foundation/design.md)。

## E-02 · Connection & Session：提前验证关键假设

**背景：**真实浏览器钱包连接能力关系到后续 CLI 的交付价值。

**做法：**先利用现有 HTTP 能力完成首次连接页面，再实现完整 CLI。PR 2-6a（#30）记录 MetaMask 和 Fluent EVM 的人工首次连接结果；PR 2-5b（#34）随后接入正式 CLI 发起流程。

**复用规则：**优先验证可能改变后续设计的假设。已有接口足以验证时，不必先完成全部外围组件。中间验证的范围必须明确。

来源：[源仓库 Iteration 02 Plan](https://github.com/Conflux-Chain/wallet-bridge/blob/e86112f22843bc336c956fd85cac873c3f468461/docs/iterations/02-connection-session/plan.md)、[PR #30](https://github.com/Conflux-Chain/wallet-bridge/pull/30)。

## E-03 · Single Transaction：区分验证环境

**背景：**单笔交易涉及真实钱包和链上结果，模拟测试不能证明真实广播成功。

**做法：**验收文档将 A-07～A-16 的场景关联到测试文件。记录模拟钱包完成组合流程，同时明确真实钱包广播和回执检查按用户要求跳过、未验证。已有公开交易的回执脚本检查不被当成当轮真实交易验收。

**复用规则：**验收标准、实际验证及其限制必须分别记录。用户允许跳过某项检查不等于该检查通过。

来源：[源仓库 Iteration 03 Acceptance](https://github.com/Conflux-Chain/wallet-bridge/blob/e86112f22843bc336c956fd85cac873c3f468461/docs/iterations/03-single-transaction/acceptance.md)。

## E-04 · Decision Replacement：保留被否决方案

**背景：**早期 D-019 采用按请求及 Session 划分凭据；用户随后质疑其复杂性。

**做法：**D-034 明确新的信任假设：同一系统用户主动运行的本地 client 可信。改用单份服务凭据，保留浏览器授权及用户确认等边界，不再承诺 client 间隔离。旧决定仍保留，并注明替代关系；强隔离留待真实需求出现。

**复用规则：**决策可被证据或新约束推翻。保留旧决定、修改原因、适用范围和重新评估条件，防止未来重复引入已否决的设计。

来源：[Decisions · D-019 / D-034](https://github.com/Conflux-Chain/wallet-bridge/blob/e86112f22843bc336c956fd85cac873c3f468461/docs/decisions.md)、[源仓库 Iteration 00 Design](https://github.com/Conflux-Chain/wallet-bridge/blob/e86112f22843bc336c956fd85cac873c3f468461/docs/iterations/00-foundation/design.md)。

## E-05 · Task / PR：逐单元交付和证据追踪

**背景：**连接与会话涉及存储、协调、HTTP、页面和 CLI，无法用一个容易评审的变更安全完成。

**做法：**源仓库 Iteration 02 的 Plan 将任务拆分为单目标 PR，并为每个 PR 列出边界、验证重点及实际状态。最终 PR #35 汇总组合验收，记录合并提交 `a851890` 和三平台 CI 链接。

**复用规则：**根据依赖和评审负担拆分，而非固定行数。每轮还需要组合验收；不能将所有局部 PR 合并直接视为整体验收通过。

来源：[源仓库 Iteration 02 Plan](https://github.com/Conflux-Chain/wallet-bridge/blob/e86112f22843bc336c956fd85cac873c3f468461/docs/iterations/02-connection-session/plan.md)、[PR #35](https://github.com/Conflux-Chain/wallet-bridge/pull/35)。

## E-06 · Local Trial：真实用户反馈与复测

**背景：**模拟环境和接口测试无法覆盖全部真实体验问题。

**做法：**候选版本按轮次记录源提交、体验指南与反馈。第 4 轮（源提交 `075a141`）记录原反馈 14～18 的用户复测通过，并新增 19～21。第 19 项已记录人工验收通过；第 20 项为 Current 中下一项讨论内容。发布仍待用户确认。

**复用规则：**保留原反馈编号及初始描述，修复后复测同一编号。候选版本与验收结果可追溯；正式交付使用最终确认的产物。

来源：[Local Trials](https://github.com/Conflux-Chain/wallet-bridge/blob/e86112f22843bc336c956fd85cac873c3f468461/docs/local-trials/README.md)、[Round 04 Feedback](https://github.com/Conflux-Chain/wallet-bridge/blob/e86112f22843bc336c956fd85cac873c3f468461/docs/local-trials/v0.1.0/round-04/feedback.md)、[Current](https://github.com/Conflux-Chain/wallet-bridge/blob/e86112f22843bc336c956fd85cac873c3f468461/docs/iterations/current.md)、[Release](https://github.com/Conflux-Chain/wallet-bridge/blob/e86112f22843bc336c956fd85cac873c3f468461/docs/iterations/06-release-upgrade/release.md)。
