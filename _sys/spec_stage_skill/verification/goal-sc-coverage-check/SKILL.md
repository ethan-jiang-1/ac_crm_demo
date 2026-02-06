---
name: goal-sc-coverage-check
description: 检查US→GOAL→SC覆盖完整性（默认SSOT=US），确保每个US都有对应的GOAL和SC；source_vs仅可选横向校验。当GOAL和SC创建完成后使用。
---

## goal-sc-coverage-check: GOAL-SC覆盖率检查

### 描述
检查US→GOAL→SC覆盖完整性（默认SSOT=US），确保每个US都有对应的GOAL和SC；如GOAL填写source_vs，则可额外校验VS存在性。

### 适用场景
- GOAL和SC创建完成后
- Self-Reflection报告覆盖率时
- CONSTRAINT验收前的预检

### 输入
- requirements/（所有US；或从registry中提取US清单）
- verification/*/goal.md（所有GOAL；🚨 禁止 `goals*.md` 聚合索引宿主）
- verification/*/sc.md（所有SC；禁止 verification_scenarios*.md 旧聚合宿主）
- design/（可选：当GOAL填写source_vs时，用于校验VS存在性）

### 输出
- 覆盖率完整性报告（markdown）
- 覆盖率百分比（如"85%，12/14个US有对应GOAL+SC"）
- 缺失清单（哪些US→GOAL→SC链路不完整）
- 修复建议（建议补全的GOAL/SC）

### 执行策略
1. 扫描 requirements/ 或 registry，提取所有 US（格式：US-<SN>-NNN）
2. 扫描 verification/*/goal.md，提取每个GOAL的 `primary_us/source_us/sc_ref`（以及可选 `source_vs`）
3. 扫描 verification/*/sc.md，提取每个SC的 `id: SC-<SN>-NNN` 与 `primary_us/source_us`
4. 验证链路完整性：US → GOAL → SC
   - US 覆盖：每个 US 至少 1 个 GOAL（按 GOAL.primary_us/source_us）
   - GOAL→SC 配对：每个 GOAL 的 `sc_ref` 指向的 SC 必须存在；且同一 slice_dir 内必须存在配对的 sc.md
5. （可选）若GOAL填写source_vs：校验其指向的 VS 存在（从design/提取 VS-<SN>-NNN）
6. 计算覆盖率（完整链路数 / 总US数），生成缺失清单与最小修复建议

### 价值
- **SPEC组织**: 提前发现覆盖缺口，避免验收失败
- **PM/BA**: 确保所有US都有测试覆盖
- **Dev**: 清晰的测试覆盖范围，避免遗漏

### 验收标准
- L1: ≥90% 覆盖率
- L2: ≥95% 覆盖率
- L3: 100% 覆盖率
