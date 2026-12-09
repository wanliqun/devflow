# Change log

## v1.0 Preview · Git Commit、PR 与决策写作规范

- 2026-12-09：为减少 Agent 生成的标题、PR 正文和验证表述差异，在 Writing Guide 统一 Git commit 和 PR 的默认写法，补充产品规划、功能开发和缺陷修复示例，便于人工评审和追溯工程历史。
- Workflow 和 Development Reference 引用同一写作规范，Plan 模板沿用项目 Workflow。写作规范明确各类 PR 应关联的工程资产，以及合并状态、合并提交和合并后 CI 的记录位置。修订限于文档，已有项目按原有升级流程决定是否采用。
- 实际项目中的方案简称和聊天指代让决策难以独立理解。Writing Guide 增加 Context Independence，明确多方案、修订或组合方案、成组约束、简单决定和历史资料缺失的记录方式。Workflow、Decisions 模板和 Planning Reference 引用同一原则。

## v1.0 Preview · Incremental persistence patch

- 2026-12-07：实际产品规划发现，已有渐进规划和按需建立文档的规则没有明确已确认内容的及时持久化时机，可能使 Evolutionary 的跨阶段需求只停留在 Decisions 或 Current，延迟建立或更新 Requirements。
- 修订 `assets/baseline/workflow.md`，区分 Progressive Elaboration 与 Incremental Persistence，明确首次确认、后续增量、授权边界、未确认内容和权威来源同步；修订 `references/planning.md`，补充 Evolutionary Requirements、Phase、Iteration Spec 及 Decisions 的具体持久化行为。`assets/templates/requirements.md` 保持不变，其现有内容边界已足够。历史验收与冻结记录、已有项目规则和授权机制不变，不自动迁移。

## v1.0 Preview · Iteration 03 naming update — DevFlow

- 2026-12-04：按用户确认，更名为 DevFlow（完整定位：Agentic Engineering Playbook），Skill ID 与包内根目录统一为 `devflow`；调用改为 `$devflow`。保留 vibe coding 等适用场景关键词。版本和验收状态不变。
- 仅修改 `SKILL.md` 的名称、描述与标题，以及 README 和本日志；所有工程基线、模板、References、案例及历史 review 文件保持原字节。原包 `vibe-coding-playbook-iteration-03.zip` 独立保留，SHA-256：`c67675bdfbec1546b98ee02cdf292a6c0a03d2449035844b4565a1adc4e59270`。
- 静态检查：40 份文件，无增删；37 份逐字节一致；YAML 名称与目录一致，现行调用示例已更新，相对链接及 ZIP 完整性检查通过。Codex 实际加载、自动匹配未实测；不重新执行历史验收，不自动修改项目或远程仓库。
- 旧 Skill 备份到搜索路径之外并移除或替换后使用新目录；历史记录中的旧名称不改写。停止主动优化，后续按真实项目反馈演进。

## v1.0 Preview · Iteration 03 quality hardening

- 2026-12-04：按用户确认的独立评审决策修订 Current、意图路由、授权恢复、验证安全边界和 Git 权限；修正来源版本与案例命名。
- P2-02 延后；保留历史验收和原始交付包，不自动迁移已有项目。静态检查与待实测事项见[本轮质量修订记录](review/iteration-03/quality-hardening.md)。

## v1.0 · Iteration 02 candidate — Trial 04

- 2026-12-04：Iteration 整体验收五项获用户确认通过；累计 20/20。用户要求停止后续专项测试，反馈复测、完整回归及试点按需验证，未计通过。
- 补充 README 日常短指令和 Skill 可选使用说明；仅更新记录与使用指南，不修改 Skill 行为或冻结工程资产。短指令及脱离 Skill 的完整流程尚未实测。

## v1.0 · Iteration 02 candidate — Trial 03

- 2026-12-04：受控测试失败处理、全新会话恢复、授权修复及复测五项获用户确认通过；累计 15/15，无缺陷反馈。
- 仅更新验收、计划、体验指南及交付记录；Skill 实现及工程资产不变。下一轮验证 Iteration 整体验收。

## v1.0 · Iteration 02 candidate — Trial 02

- 2026-12-03：Task 开发、测试及真实 PR/CI/授权合并五项获用户确认通过；累计 10/10，无缺陷反馈。
- 仅更新验收、计划、体验指南及交付记录；Skill 实现及工程资产不变。下一轮验证失败处理及全新会话恢复。

## v1.0 · Iteration 02 candidate — Trial 01

- 2026-12-03：Iteration 规划五项获用户确认通过，无缺陷反馈。
- 仅更新验收、计划、体验指南和交付记录；Skill 实现及工程资产保持原样。下一轮验证 Task 开发、测试和 PR 交付。

## v1.0 · Iteration 02 candidate

- Iteration 01 获用户明确确认冻结；保留历史验收记录。
- 扩展 Skill 路由及规划交接；新增开发、验收 Reference，四份迭代及两份体验模板。
- 已有 Baseline、Template、Example 保持原样；实际体验待验。

## v1.0 · Iteration 01 candidate — Trial 06

- 2026-12-03：已有项目安全接入五项获用户确认通过，无缺陷反馈；六轮累计 31/31 项。
- 仅更新审查与交付记录；等待 Iteration 01 冻结确认，不启动 Iteration 02。Skill 行为与工程资产不变。

## v1.0 · Iteration 01 candidate — Trial 05

- 2026-12-03：记录 Standard 初始化五项用户验收通过，无缺陷反馈；累计 26/26 项用户确认。
- 仅更新审查与交付记录，下一轮验收已有项目安全接入。Skill 行为与工程资产不变。

## v1.0 · Iteration 01 candidate — Trial 04

- 2026-12-03：记录独立新会话恢复五项用户验收通过，无缺陷反馈；累计 21/21 项用户确认。
- 仅更新审查与交付记录，下一轮验收 Standard 初始化。Skill 行为与工程资产不变。

## v1.0 · Iteration 01 candidate — Trial 03

- 2026-12-03：记录 Phase 规划五项用户验收通过，无缺陷反馈；累计 16/16 项用户确认。
- 仅更新审查与交付记录，下一轮验收独立新会话恢复。Skill 行为与工程资产不变。

## v1.0 · Iteration 01 candidate — Trial 02

- 2026-12-03：记录 Evolutionary 产品规划五项用户验收通过，未收到缺陷反馈。
- 更新验收记录、计划及交付说明；Skill 行为和工程资产不变。下一轮验收 Phase 规划。

## v1.0 · Iteration 01 candidate — Trial 01

- 2026-12-03：记录 Evolutionary 初始化六项用户验收通过。
- 更新验收记录、计划与交付说明；无 Skill 行为变更，其他试点待测。

## v1.0 · Iteration 01 candidate

- 新增 Skill 入口、初始化和规划流程、原则导航。
- 新增九份产品、阶段及入口文档模板。
- 冻结 Iteration 00 基线；原始三份规则和案例保持字节不变。
- 新增范围、计划和验收记录。真实 Codex 试点仍待执行。

## v1.0 · Iteration 00

- 提取 Wallet Bridge 工程机制，完成三份完整基线、六个案例及来源映射。
- 用户明确评审并冻结本轮。
