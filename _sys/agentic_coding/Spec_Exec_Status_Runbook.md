# Spec / ExecSpec 状态查询 Runbook

> 📌 定位：仅处理“现在到哪了 / 下一步是什么”类查询；**只读，不改写任何文件**。
> 🎯 目标：给出清晰状态 + 单一 Next；不跨阶段，不引入新流程。

## 0) 前置约束（必须遵守）

- **根目录确认**：项目根目录下必须存在 `spec/` 与 `_sys/`。
- **SSOT 边界**：
  - Session 1/2 状态只看 `spec/spec_dashboard.md`（唯一入口）
  - Session 3/4 只读 `spec/spec_dashboard.md`，不得修改（需用户明确授权）
  - ExecSpec 进度只看 `_exec_specs/_current/master/ExecSpecMasterDashboard.md`
  - 管理事实/工单只看 `_exec_specs/_current/_iteration_control/work_items.md`
- **只读**：本流程不更新 `spec_dashboard`，不更新 ExecSpec Dashboard。

## 1) 模式选择（默认偏保守）

- **默认**：仅汇报 Spec 状态。
- **仅当用户明确提出 ExecSpec/编码/执行状态**时，才进入 ExecSpec 状态查询。
- 若用户要求“两个都看”，按 **Spec → ExecSpec** 顺序输出。

## 2) Spec 状态（只读）

1. 读取 `spec/spec_dashboard.md`
2. 汇报两块信息：
   - `## 阶段进度`（Stage 1/2/3 的 `- **状态**:`）
   - `## 意图状态追踪`（当前哪一行是 🔄/✅/🔒）
3. **Next**：只给当前阶段内的下一步（不越界，不主动跳阶段）

## 3) ExecSpec 状态（只读）

1. 检查 `_exec_specs/_current/README.md`
   - **不存在**：说明 ExecSpec 未就绪，**只给 1 个推荐 Next**：
     - `Next: 继续当前 spec 推敲`
   - 若用户明确要求进入 ExecSpec，再引导到：`_sys/ENTRY_BUILD_EXEC_SPECS.md`
2. **存在**：
   - 读取 `_exec_specs/_current/README.md`
   - 读取 `_exec_specs/_current/master/ExecSpecMasterDashboard.md`
   - 读取 `_exec_specs/_current/_iteration_control/work_items.md`（若不存在则注明缺失）
   - 报告 `## Progress Snapshot` 的**最新一条**记录（Status/Evidence/Next）
   - 汇报 `work_items.md` 的 `Current Board` 摘要与最新 `Snapshots` 一条（若为空则说明“未开始登记”）
   - **Next**：优先使用 Snapshot 中的 `Next`；若缺失则回落到 `work_items` 的 `Next`

## 4) 输出格式（固定骨架）

```
Spec 状态:
- Stage 1/2/3: ...
- 意图状态: ...

ExecSpec 状态:
- <not ready | last snapshot>
- <optional: work_items summary>

Next:
- <one next>
```
