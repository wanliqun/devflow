# Vibe Skill 工程质量评审报告

## 评审范围与方法

本次检查覆盖 `SKILL.md`、README、CHANGELOG、三份 Baseline、五份 References、全部产品/迭代/体验模板、Wallet Bridge 案例及 Iteration 00–02 审查记录。包内共有 38 份 Markdown 文件，约 1,485 行。

检查了实际文件内容、相对引用、职责边界、初始化后的项目文件集合、流程状态和历史验收记录。当前工作目录没有 Git 元数据，也没有可用的 Codex 可执行程序，因此没有把历史用户确认、历史哈希或临时夹具记录当作本轮可复现运行证据。包内扫描到的目标项目路径链接属于模板实例化后的预期路径，不是 Skill 包内坏链。

## 总体结论

整体设计合理，已形成从初始化、产品规划、迭代 Spec/Design/Plan、Task/PR、测试验收、真实反馈、复测、发布到恢复交接的文档闭环。Workflow 作为规则权威，References 作为活动路由，Templates 作为内容指导，职责划分清楚。授权边界、保留已有改动、禁止降低测试标准、区分验证层次和保留失败证据等机制成熟，适合保留。

没有发现 P0 问题。当前版本可以作为受控项目的 Preview 使用，尤其适合有人审阅、授权明确、环境可控的初始化和迭代开发。它还不能把“初始化后完全不加载 Skill”或“只输入继续/评审/验收即可稳定推进”视为已证实能力。新项目 Current 落点、授权上下文持久化和验收副作用门槛应先澄清，之后再做最低成本实测。

## 各维度评价

| 维度 | 评价 | 依据 |
|---|---|---|
| 设计合理性 | 良好 | `assets/baseline/workflow.md:9-16` 统一 Standard 与 Evolutionary，`workflow.md:18-38` 建立权威来源，`review/iteration-02/design.md:3-12` 明确增量扩展而不另建流程。 |
| 逻辑与语义 | 基本正确，有边界歧义 | 初始化指针和本地 commit 授权的规则需要统一，见 P1-01、P2-01。 |
| 一致性 | 良好 | Baseline、References、Templates 的职责大体一致。References 重复部分 Workflow 规则是为了活动入口，当前没有证据表明需要删除。 |
| 功能完整性 | 设计闭环完整，运行证据不完整 | `references/development.md`、`references/acceptance.md` 覆盖开发到发布。反馈复测、完整回归、脱离 Skill 的完整闭环仍在 `review/iteration-02/acceptance.md:12-24` 标为未验证。 |
| 易用性 | Skill 内较好，脱离 Skill 后有缺口 | README 提供短指令，但项目初始化后不会复制该路由表。项目文件主要依赖 Current 和模型推断，见 P1-02。 |
| 独立性 | 核心开发可独立，复杂体验流程未充分独立 | 初始化复制 Baseline、项目 README 和 Current，未复制 References 或 Templates。日常 Spec/Plan 可依据 Workflow 继续，体验反馈字段需要重新构造。 |
| 文档质量 | 良好 | Writing Guide 要求事实、提案、决策、验证和限制分离，历史记录也明确区分用户确认与独立复核。 |
| 上下文效率 | 设计方向正确，存在可测的重复读取 | `SKILL.md:13` 要求按需读取，References 又复述部分 Workflow。当前分层有可读性价值，不建议没有 Token 或误读数据前删除。 |
| 工程安全性 | 基础护栏强，验收前置门槛不足 | AGENTS 和 Workflow 禁止未经授权的远程操作、覆盖改动和降低测试标准，但通用验收入口没有强制环境和副作用检查，见 P1-03。 |
| 可维护性与复杂度 | 良好 | 没有脚本、状态引擎或运行时依赖，`README.md:51` 的范围控制合理。 |
| 命名与拼写 | 未见明显拼写错误 | 术语总体稳定。案例中的 “Iteration 02” 指源仓库轮次，和本包轮次存在上下文混淆，列为 P3。 |

## 发现的问题

### P1-01  新项目缺少规划文档时，Current 的目标文件规则互相牵制

- **问题描述**：初始化要求 Current 指向 Standard 的 Requirements 或 Evolutionary 的 Blueprint，同时又禁止自动创建空的 Requirements、Blueprint 等文件。
- **证据**：`references/initialize.md:25`、`references/initialize.md:27`；`assets/templates/current.md:25` 要求不得引用不存在的文件；`assets/baseline/workflow.md:20` 要求入口只指向实际存在的文档。
- **原因**：没有规定“规划文档尚不存在”时 Current 应使用非链接的 Activity/Next Action，还是先创建带真实内容的规划文档。
- **触发场景**：空项目初始化，用户只确认工程契约但尚未确认产品目标。AI 可能生成悬空链接，也可能为了满足指针要求创建空规划文件。
- **实际影响**：新会话恢复时入口不可靠，违反“不创建空文档”和“路径有效”中的至少一条，容易导致后续模型误判当前阶段。
- **建议方案**：明确三态规则。规划文件存在时链接它，文件不存在时 Current 只写 `Activity: Product planning`、`Next Action` 和待确认主题，确认并落盘真实规划后再加链接。补一个空项目场景的静态检查和一次初始化实测即可验证。

### P1-02  脱离 Skill 后短指令和授权上下文没有确定的项目内路由

- **问题描述**：README 对“继续”“开始开发”“评审”“验收”给出了行为说明，但这部分只存在于 Skill 包 README。初始化进入项目的 README 模板不含该路由表，Current 模板也没有授权状态字段。
- **证据**：Skill 包 `README.md:18-36`；项目侧 `assets/baseline/AGENTS.md:5-9` 只要求读取 Current、README 和 Workflow；`assets/templates/current.md:3-27` 只有 Activity、Context、Next Action、Blockers；授权规则位于 `assets/baseline/workflow.md:88-100`，没有要求把当前授权范围持久化到 Current。
- **原因**：设计假定模型能从 Current、Plan、Git 和历史授权自行组合出活动路由，但项目文件没有统一表达当前对象、分支、只读/可写状态和授权范围。
- **触发场景**：关闭旧会话后只输入“继续”或“评审”。Current 只写“开发中”或“下一步处理 Task”，而旧授权只存在聊天中，模型可能停滞，也可能把讨论或验收意图误作写入授权。
- **实际影响**：核心恢复能力依赖模型推断，跨会话的安全边界和简单指令行为不可重复。该缺口目前没有独立运行验证，并不等于已发生越权。
- **建议方案**：在项目侧 Current 或 Workflow 增加一个很短的固定字段组，至少包含 `Activity`、`Object/Branch`、`Mode`、`Authorization scope`、`Next action` 和 `Blockers`。规定“授权未落盘或范围不清时只读并报告”。同时用空 Standard、空 Evolutionary 和已有 Task 三个夹具卸载 Skill，逐一输入短指令，检查是否只读、是否正确停在授权边界。

### P1-03  通用验收入口没有强制的环境与副作用前置检查

- **问题描述**：验收流程要求按项目实际运行单元、集成、端到端或真实环境检查，并在“必要时”确认数据、环境、权限和安全边界，但没有把环境隔离和副作用确认设为开始验收的必需门槛。
- **证据**：`references/acceptance.md:7-18`；`assets/baseline/workflow.md:96-98` 规定自动化验收由 AI 执行；对比体验指南在 `review/iteration-02/trial-guide.md:29-40` 明确要求测试远程、非生产目标和单独授权，说明通用入口的约束更弱。
- **原因**：“验收当前迭代”既可能只是整理证据，也可能触发项目测试命令。规则没有统一要求先判断命令是否写入数据库、发送交易、调用真实外部服务或使用生产凭据。
- **触发场景**：用户只输入“验收”，项目的集成测试默认连接共享环境，或者真实环境检查具有不可逆副作用。
- **实际影响**：存在未经额外确认执行副作用操作的风险。Workflow 的高风险操作授权原则可以降低风险，但不能替代验收入口的明确前置判断，因此不判为 P0。
- **建议方案**：在验收入口增加四项前置检查，目标环境、数据来源、命令副作用、凭据和额外授权。环境或副作用不清时先做静态/只读检查并报告，非隔离或不可逆操作必须单独确认。用一个会写入临时数据库的测试夹具和一个只读测试夹具验证停留行为。

### P2-01  本地 commit 是否需要额外授权的语义不统一

- **问题描述**：Workflow 把本地 commit 作为本地项目的交付边界，开发 Reference 又写成“经授权的本地 commit”，两者没有说明普通开发授权是否已经包含本地 commit。
- **证据**：`assets/baseline/workflow.md:80`、`assets/baseline/workflow.md:96`；`references/development.md:31`；`assets/templates/iteration/plan.md:17`；体验指南的具体命令在 `review/iteration-02/trial-guide.md:31-40` 又明确允许创建本地 commit。
- **原因**：远程 PR、推送、合并和发布的权限边界已经清楚，本地提交被不同层级用不同强度表述。
- **触发场景**：用户授权“执行当前 Task，完成后停下”，但没有单独说是否可 commit。模型可能不必要地停下，也可能在项目规则要求人工提交时自行提交。
- **实际影响**：主要是可预测性和交接效率问题，当前没有证据表明造成越权。
- **建议方案**：统一为“本地 commit 属于已授权 Task 的实现动作，除非项目规则另有要求；远程 PR、推送、合并和发布始终单独按项目授权”。如果保留更严格策略，应在 Workflow、Reference、模板和试验指南中统一同一表述。

### P2-02  复杂体验闭环在脱离 Skill 后缺少稳定的字段来源

- **问题描述**：初始化后的项目没有复制 Trial Guide、Feedback、Iteration Acceptance 模板或 References。Workflow 能描述原则，但复杂体验反馈和跨版本复测的记录字段需要模型重新构造。
- **证据**：`references/acceptance.md:30-40` 依赖 Trial Guide、Feedback 和修复迭代；初始化复制清单只列 `references/initialize.md:15-21` 的三份 Baseline、README 和 Current；`assets/templates/trial/guide.md:5-15`、`assets/templates/trial/feedback.md:5-14` 定义的字段不会进入项目。
- **原因**：模板被定位为按需内容指导，这降低了初始化负担，但没有给项目侧留下一个最小字段索引。
- **触发场景**：用户卸载 Skill 后要求收集真实反馈、按编号复测或准备发布候选。
- **实际影响**：核心开发仍可继续，但体验记录的一致性和跨会话可恢复性下降。这是能力缺口，不是已证实的流程失败。
- **建议方案**：先按现状实测。若真实项目需要脱离 Skill 完成体验闭环，只添加一个项目侧短清单，列出候选身份、反馈编号、复测、证据和发布限制，不复制全部模板。

## P3 与维护性观察

### P3-01  初始化 Reference 中的 Workflow 版本文字容易造成版本误读

`references/initialize.md:23` 要求把项目 Workflow 版本说明写成“Iteration 00 冻结基线（Iteration 01 接入）”，而当前包已是 Iteration 02。`review/iteration-02/design.md:16` 说明这是历史来源标记，所以不构成流程错误，但新项目读者可能把它理解为当前 Skill 版本。建议以后改成“来源基线版本”字段，或使用中性版本说明。

### P3-02  案例中的源仓库轮次名称可能与本包轮次混淆

`assets/examples/wallet-bridge/README.md:21`、`:51` 使用“Iteration 02”描述 Wallet Bridge 源仓库。当前包也有 `review/iteration-02`，在评审或恢复时容易误把案例轮次当成本包证据。建议写成“源仓库 Iteration 02”，并为 PR/案例链接记录固定提交或合并 SHA，减少外部页面变化带来的复查漂移。

## 值得保留的实践

- `assets/baseline/workflow.md:18-38` 将 Current、Plan、Git/远程平台分别作为工作位置、计划证据和事实状态来源，避免单一文档伪造状态。
- `assets/baseline/AGENTS.md:18-24` 明确先定义 Task、复用现有能力、执行相称检查、保留失败，不通过削弱断言换取绿色结果。
- `references/development.md:25-31` 和 `references/acceptance.md:20-26` 明确区分本地变更、PR、合并、测试和验收，且保留未验证与失败记录。
- `assets/templates/decisions.md:5-9` 与案例 E-04 保留被替代决定、作用域和重新评估条件，适合长期维护。
- `review/iteration-02/trial-guide.md:52-63` 对受控失败、隔离夹具、失败证据和不得破坏生产代码设置了具体护栏。
- `review/iteration-02/acceptance.md:3-24` 和 `review/iteration-01/acceptance.md:17-18` 明确区分用户确认、静态检查、历史记录和本轮独立复核，没有把 51 项用户确认写成独立运行证明。
- 无脚本、CLI、数据库或状态引擎，减少了安装和维护面。不要为了修复上述边界再引入状态系统。

## 建议保持现状的内容

- 保留 Workflow、References、Templates 三层职责。References 的少量重复是入口可读性成本，不足以支持当前就删除规则或强行压缩文件。
- 保留 Standard 与 Evolutionary 共用迭代流程，以及局部修复可用轻量流程的设计。它同时覆盖小项目和长期演化项目，没有显示出需要增加项目模式的证据。
- 保留“模板是内容指导，不是空文件清单”的约束，避免初始化制造大量空文档。
- 保留不自动迁移已接入项目、不覆盖用户改动、不自动执行远程操作的默认边界。
- 保留当前 Preview 定位。历史用户验收记录有明确限制，不能直接升级为正式 v1.0 或全环境通过。

## 尚未验证事项与最低成本验证

| 事项 | 当前状态 | 最低成本验证 |
|---|---|---|
| 初始化后完全不加载 Skill 的日常开发闭环 | `review/iteration-02/acceptance.md:13,24` 标为待验 | 在一次临时 Standard 项目和一次 Evolutionary 项目中初始化后卸载 Skill，执行 Spec → Task → 测试 → 恢复 → 验收。保留文件差异和 Git 状态。 |
| “继续”“开始开发”“评审”“验收”的短指令 | README 有说明，项目侧未独立验证 | 分别在规划中、Task 开发中、测试失败后和验收前输入短指令，检查 Current、Plan、Git 和写入权限。 |
| 验收命令的真实副作用边界 | 体验指南有远程测试护栏，通用入口未验证 | 使用只读夹具和写临时数据夹具，确认未明确授权时不会触发外部或不可逆操作。 |
| 反馈编号、候选版本和复测跨轮追踪 | `review/iteration-02/plan.md:11-15` 标为延后 | 用一个可复现反馈完成一次 Trial Guide → Feedback → 修复 Plan → 同编号复测。 |
| 历史 PR、CI、用户日志与临时夹具记录 | 多处明确没有原始证据 | 若要把历史验收升级为组织级证据，保留脱敏日志、候选包、命令和提交 SHA。当前只需维持“未独立复核”标记。 |
| Wallet Bridge 来源许可与外链可达性 | `review/iteration-00/source-and-delta.md:9`、`review/iteration-02/acceptance.md:24` 标为未核实 | 正式公开或组织分发前核对许可证、固定提交页面和链接可达性。 |

## 最小改进顺序、收益与代价

1. 先修正 P1-01 的 Current 三态规则。收益是消除空项目初始化的悬空链接和空文档冲突，代价是一段很短的规则和一个静态测试案例。
2. 再把 P1-02 的路由和授权字段写入项目侧 Current/Workflow。收益是降低跨会话误判和重复提问，代价是每个项目 Current 多几个字段，需要保持更新。
3. 为 P1-03 增加验收环境、副作用和凭据前置检查。收益是降低真实环境误操作风险，代价是验收开始前多一次只读判断。
4. 统一 P2-01 的本地 commit 语义。收益是减少不必要停顿和授权争议，代价接近于零。
5. 只有在脱离 Skill 的实际项目中出现记录不一致时，再采用 P2-02 的最小字段清单。不要预先复制全部 Templates。

## 投入实际项目的建议

可以投入真实项目作为受控 Preview，前提是人类继续确认产品和高风险边界，项目使用隔离或明确授权的测试环境，并把当前版本的未验证项视为限制。暂不建议把它宣传为已证明的正式 v1.0，也不建议依赖裸“继续”或裸“验收”在未知环境中自动执行写入操作。完成 P1-01、P1-02、P1-03 的规则澄清和最低成本实测后，再决定是否扩大到团队级的脱离 Skill 日常使用。

本报告只做评审和建议，没有修改现有 Baseline、References、Templates、Examples、Skill 行为或历史验收记录。
