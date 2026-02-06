# SPEC_ARCHIVE_KEY_SSOT（归档键单一事实源）

## 定义（SSOT）

- `ARCHIVE_KEY`：归档键（对齐标识），用于将 spec 验证归档与 ExecSpec 归档对齐。
- 格式：`YYYYMMDD_HHMM`（本地时间，24小时制），示例：`20260122_1430`
- 语义：`ARCHIVE_KEY` 视为**不透明字符串**（opaque token），只用于对齐/索引；不要从中推导业务含义。

## 目录命名与对齐规则（必须一致）

- ExecSpec 归档（只读）：`_exec_specs/_archive_<ARCHIVE_KEY>/`
- Spec 验证归档（只读）：`spec/_verification_archive_<ARCHIVE_KEY>/`
- Slice 归档宿主：`spec/_verification_archive_<ARCHIVE_KEY>/<slice_id>/`（内含 `goal.md` + `sc.md`）
- Registry 归档快照：`spec/_verification_archive_<ARCHIVE_KEY>/registry_snapshot.md`（只读；不影响当前 Registry）
- **对齐硬规则**：同一轮归档必须使用同一个 `<ARCHIVE_KEY>`（spec 与 exec 两侧一致）。

## 冲突与兼容（HITL）

- 同分钟冲突：若目标 `_exec_specs/_archive_<ARCHIVE_KEY>/` 或 `spec/_verification_archive_<ARCHIVE_KEY>/` 已存在 → 必须 HITL，选择新键（例如等待下一分钟重试），并确保双侧一致。
- Legacy 兼容：历史可能保留 `itrNNN` 归档目录；默认视为只读历史（不自动重命名、不应导致审计/修复失败）。如需迁移必须 HITL 并制定映射方案。

## 文档记号说明（避免误读）

- 部分文档可能写 `_archive_YYYYMMDD_HHMM/` 或 `_verification_archive_YYYYMMDD_HHMM/` 表示“命名模式”；字面目录名以本 SSOT 为准：`_archive_<ARCHIVE_KEY>/` / `_verification_archive_<ARCHIVE_KEY>/`。
