# Current · 模板指南

用途：定位下一项工作，而不是复制所有进度或决策。

建议结构：

```markdown
# Current

- Activity: Product planning

## Context

- [工程工作流](workflow.md)

## Next Action

讨论产品目标与范围。

## Blockers

无（仅在实际无已知阻塞时填写）。
```

按实际情况替换活动和下一步。已启动 Phase 或 Iteration 时才加入其名称与链接；Task 以 Plan 为准。讨论阶段可记录一个待确认主题。Standard 的 Requirements 或 Evolutionary 的 Blueprint 尚未建立时，只记录 Product planning 和下一步讨论内容；存在真实文档后再链接。不得引用不存在的文件，不为链接创建空文档，不复制 PR 或分支状态。必要时引用实际决策 ID 或 Plan 中有效的授权记录；Current 不授予权限，无法核实授权时按 Workflow 只读核对。

完成条件：新会话能定位相关文件与下一步，阻塞真实，路径有效，未确认内容不会被误读为授权。
