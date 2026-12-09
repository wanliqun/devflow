# 产品与阶段规划

目标：让人类能够理解和确认产品方向，并让下一步工作有明确依据。流程遵循项目 Workflow；使用 [Writing Guide](../assets/baseline/doc-writing-guide.md) 的表达规则。模板只是内容指导。

## 1. 确定规划入口

读取 Current、现有产品文档及有关决策。已确认且仍适用的内容直接沿用；只讨论新信息或冲突，不自动重审冻结蓝图。明确当前问题及其影响范围，按实际需要选择下表中的资产。

| 资产 | 何时使用 | 模板 |
|---|---|---|
| Blueprint | Evolutionary 长期方向；Standard 按需 | [Blueprint](../assets/templates/blueprint.md) |
| Requirements | Standard 的已确认产品需求；Evolutionary 的长期全局行为逐步累积 | [Requirements](../assets/templates/requirements.md) |
| Roadmap | 产品目标足够明确，安排交付顺序 | [Roadmap](../assets/templates/roadmap.md) |
| Phase | Evolutionary 即将启动的阶段 | [Phase](../assets/templates/phase.md) |
| Architecture | 已观察或确认的跨模块结构 | [Architecture](../assets/templates/architecture.md) |
| Decisions | 重要选择或替代决定 | [Decisions](../assets/templates/decisions.md) |
| 全局 Acceptance | 已确认的关键场景及长期回归要求 | [Acceptance](../assets/templates/acceptance.md) |

## 2. 逐步讨论

每次选择 1～3 个相关问题。先说明目标、已有事实和约束，再比较真正可行的选项及代价，提出建议。没有重要取舍时不制造选项。用户确认前用“提案/待确认”标记；不能把沉默视为批准。

Standard：先确认产品目标、用户场景、边界、核心行为和必要约束，再安排 Iteration 路线。无需预先细化每轮实现。

Evolutionary：先确认长期目标、领域、边界、原则、质量属性、风险及演化机制，再将 Roadmap 细化为 Phase。Blueprint 可描述宏观阶段方向；具体阶段顺序和依赖由 Roadmap 维护。全局 Requirements 在首次出现需要跨阶段遵守的已确认行为或长期约束、且获得写入授权时建立最小内容，后续确认相关需求时增量更新。阶段性需求记录在 Phase，局部需求记录在 Iteration Spec。无需穷尽未来需求。

Phase：只细化即将启动的阶段。确认阶段目标、范围、需求、迭代顺序与阶段验收条件。默认一个 `phase.md`；依实际需要拆分，不复制全局架构或决策。阶段目标和验收需用户确认。

Architecture：说明当前事实与已批准目标设计，区分尚未实现的部分。重大技术栈与模块边界先讨论；局部设计交给当轮 Design。不自动从宏大愿景推出技术栈。

## 3. 持久化和推进

得到写入授权后，按增量持久化原则处理本次确认结果。首次出现需要长期维护的内容时建立最小对应文档，后续确认结果直接增量更新，不等待规划活动结束。没有有效内容时不创建空文档；提案、假设和推断保持待确认状态。删除作者指导和无意义占位符；保留真实待决问题和已知限制。重要选择按 [Context Independence](../assets/baseline/doc-writing-guide.md#context-independence) 原则记入 Decisions；若产生新的产品行为、约束或设计变化，同步更新受影响的权威文档并保留来源；历史替代关系保留。

确认产品方向后才进入路线规划；确认阶段范围、首个 Iteration 的目标和阶段验收后，更新 Current 指向迭代规划。不要提前创建所有 Iteration 目录。全局 Acceptance 是场景索引，不是已测试证明。

用户只讨论时，输出提案，不修改项目；可提示确认后应写入哪些文档。产品方向、阶段目标和已确认验收条件发生变化时，回到相应层级重新确认。路线调整不自动改变需求。

**交接：**首轮目标明确后，按 [迭代规划](development.md#1-迭代规划)开展 Spec / Design / Plan 讨论。确认产品或阶段规划不等于开发授权；项目冻结的 Workflow 仍独立有效。

## 4. 恢复与交接

读项目 AGENTS、README 导航和 Current；核对 Git/工作区及实际文件。根据 Current 的活动判断继续初始化、产品讨论或 Phase 规划；若已进入开发或验收，交给 [开发恢复](development.md#3-恢复与交接)或[验收流程](acceptance.md)。只读相关需求与决策，避免加载全部历史。Current 与事实冲突时先核实，再在授权内修正；不能用推测补足。

收尾记录当前活动、实际相关链接、下一项讨论、阻塞和必要决定；不用 Current 复制决策或授权正文；只链接实际存在的文件，必要时引用真实授权记录。用户已确认的结论不用重复询问。若只有讨论且未获写入授权，则报告尚未落盘的事项，不声称已保存。给出一个可直接使用的下一步短指令。
