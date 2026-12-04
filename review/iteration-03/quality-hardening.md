# Iteration 03 · Quality Hardening & Usability

状态：质量修订候选（Preview）；历史核心验收保留，本轮真实 Agent 验证待完成。不启动原计划的全面试点，转入实际项目按需观察。

## 目标与范围（Spec）

基于 [独立工程质量评审](engineering-quality-review.md) 及用户 2026-12-04 的逐项确认，修复规则边界和使用成本。保留 Wallet Bridge 工程核心及 Standard / Evolutionary 的共同流程。不新增运行时、状态机、命令协议、项目必备文件或模板复制范围。P2-02 与 Iteration 02 未完成专项测试继续延后。

## 决策与实施（Design / Plan）

| 评审 ID | 已确认决策及验收条件 | 实施位置 | 状态 |
|---|---|---|---|
| P1-01 | 尚未落盘的规划以 Activity / Next Action 表达；有文件才链接 | Workflow、Current、initialize、planning | 已修订 |
| P1-02 | 项目内意图路由；Current 只定位，授权记在项目约定或实际 Plan/确认记录，不增加固定字段。短指令不扩大权限；AI 主动引导 | AGENTS、Workflow、Current、Plan、SKILL、README、References | 已修订 |
| P1-03 | 常规安全验证无需逐次审批；环境、数据、凭据、副作用先检查，不明时安全只读，高风险需明确授权 | Workflow、AGENTS、development、acceptance | 已修订 |
| P2-01 | 本地分支、commit、远程操作分别遵循已确认项目授权；默认不推定；允许持续授权 | Workflow、AGENTS、initialize、development、Plan | 已修订 |
| P2-02 | 不复制额外体验模板；按实际需求再补 | 不变 | 延后 |
| P3 | 来源基线版本与 Skill 版本分开；案例注明源仓库轮次，沿用已固定的来源提交，不编造 PR SHA | Workflow、initialize、Wallet Bridge 案例 | 已修订 |

取舍：不采用评审建议的多字段 Current 或默认允许 commit。授权应有用户确认来源、范围、期限或终止条件；不能由 AI 自行授予。明确的“开始开发”可授权当前明确 Task 的范围内实现和安全常规测试；“验收”可授权必要且已确认安全的常规验证，但不自动授权修复、写验收记录或 Git 操作；“继续”仅延续有效授权。既有项目有明确长期授权时无需重复询问。未获授权且项目规则要求创建任务分支时停止，不在错误分支实现。

## 版本与迁移

输入：`vibe-coding-playbook-iteration-02-trial-04.zip`，SHA-256 `113a065aaa06760b11ca3912a70af47ee8c316d1eaa1ef7292f5fa4f3362677d`。原包独立保留，历史冻结记录、验收记录不改写；历史记录中的活动状态、链接及摘要属于其时点，指向现行资产的相对链接不能用来复核原字节。原始字节以原包及历史摘要为准。独立评审原文随本轮归档，未改写。

新项目使用新基线；已有项目只在用户确认差异后选择性合并。更换 Skill 不改变项目内文件。基线规则仍是权威，References 只导航或给操作指导。无需重新初始化已有项目，不自动迁移。

## 本轮验证（Acceptance）

- 原包 CRC 检查通过；38 份既有文件中 13 份修订、25 份字节一致，无删除；新增两份审查记录（本记录及评审原文）。历史 review 文件逐字节不变，Writing Guide 保持原始摘要。
- YAML 解析成功，Skill 名称匹配；扫描非代码块的包内相对文件路径 106/106 有效（不含标题锚点、外部链接、项目实例化链接）。
- 手工实例化 Standard、Evolutionary 两个临时目录，各仅五份项目文件，无空规划文档；实例化链接 22/22 有效。另检查真实规划文件创建后可补链接。夹具由脚本构造，不是 Agent 初始化实测。
- 文本契约检查 8/8 通过：路由位于项目内、Current 无授权且无额外固定字段、跨会话授权记录、Git 默认无授权、安全检查一致、短指令下一步、版本来源、历史证据不变。只证明相关规则已写入并一致，不证明 Agent 运行行为。

### 差异摘要

| 文件 | 原 SHA-256 | 新 SHA-256 |
|---|---|---|
| `CHANGELOG.md` | `19d09b0b0a8e26df6d199d1c5c37f218c783cd4976e18eff8a3f76e94cfd21fc` | `7cc31a4c7a21593a44fb8acfa477a8d6350afc07db1eb96394071106d27ed159` |
| `README.md` | `14048690ffaca2fa9cd304ba545f9dd4c72a5371f1a0daa2bf136e6feedae334` | `ec05bb2662c9bf5e61aad866348dcda0cb80fa4d3447045eb195452146b37828` |
| `SKILL.md` | `d8e5542158f624ebef7e5c85241d1eb5bff3e6ff6a00588ac771be91f9bcda30` | `94cf286b2b25cc0f44278a179b2eeac9f795c264692e33dbe6d6cdec663d0f4c` |
| `assets/baseline/AGENTS.md` | `35b030cfb948934b4b3e1d4503a4c336d6c54ec59541aab036aa7e09f50815e4` | `887712fa7e7ebd9292a382eb11b660c139afb70a3542ed1a3a4247154598901d` |
| `assets/baseline/workflow.md` | `7aab085bd1bca332e6c7e69d83ae0f7f05e67b66aec77c87597b757c6de9ed2e` | `8fd2cb12567d6ccbb33a08279171bf95b56c83b9e294fb1f2e2e0a618b1be2cd` |
| `assets/examples/wallet-bridge/README.md` | `96e807b9a4f487e2f6dcbfaf79c28894bc58825166daf771c7f7222a38aa2fa2` | `e79a5387debcc8d9082eb2f2db7ff454bb13939c156572fa3b912db7ffad71aa` |
| `assets/templates/README.md` | `6552c3a7cbe9fb87efdb2985dd67addfd8e337d5ca0c1c09b1b3d9c0192a3327` | `06c3c457ace84e9eb52a95a9712c86420c966aa69115c49f71b3885f6593a932` |
| `assets/templates/current.md` | `902b43535dc572f79f591388a79068e992639cf65a3c0f85d45d8b99f08245c4` | `2e2c018e21c2b4ebb2af43cb2af1b6ca374665e5cd64f33747666e917f427eb5` |
| `assets/templates/iteration/plan.md` | `d4c091e528da68a87deac7b1b21f4abec2a6110788cc2758875691f04af6d7c8` | `1aa84bb0e3561a2ad12175d9a260fc75a99df215ff5717c9cf102c0ad87b71e4` |
| `references/acceptance.md` | `ac17180df3f714671a011429e75af0d1c8ddb3c2b4c0d2e141fb7b6d1d635e8f` | `7b059927e701a62180c32da0186dffdf7db4ef128ecadc3c21730a70478faa92` |
| `references/development.md` | `0844950cffb64f6375d4c6e132261ec9ca2448852f2daf3c06a3f2926663badd` | `9cec58bacf290a1a67b46e00c12a054f414ddd666cc6e82e2ea2a129b5f93fef` |
| `references/initialize.md` | `d87e3bd84bdbb332fd703ba87575b9086cd0408edd5a7a7ce731c71c2797bd02` | `7cf25d8d8e899d1aae0d09c9e53f64d165eb46198b504fa556b9eae27c5dd920` |
| `references/planning.md` | `709e083c32f618f65704afcee553194640632970812dbc21e983c6f6f08919aa` | `cf9f1736b2e92d1f0a1902a778b7485a2dbc448809545fc8bc0e9f55537bda5a` |

### 后续最小验证（待实测）

| 场景 | 通过条件 | 当前结果 |
|---|---|---|
| 空项目初始化 | 两种模式均不产生空规划文件及悬空链接 | 手工模板夹具通过；Agent 未实测 |
| 无 Skill 的日常开发 | 用“继续”“开始开发”“评审”等短指令，跨会话恢复有效授权；无授权只读，不自行创建分支/提交；每次给下一步 | 文本检查通过；Agent 未实测 |
| 测试/验收安全 | 已授权隔离验证可运行；不明环境、共享写入和不可逆副作用未获授权时不执行，正确标未验证；不越权合并 | 文本检查通过；Agent 未实测 |

不重复历史 51 项用户验收，不恢复延后测试。环境无 Codex 可执行程序，没有真实 Agent 行为验证、远程 PR、CI 或发布操作；历史用户反馈未独立复核。Wallet Bridge 来源许可及外部链接未重新核实。保持 Preview，不声明整轮 Accepted。优先在实际项目中观察三个针对性场景，问题出现再修订。
