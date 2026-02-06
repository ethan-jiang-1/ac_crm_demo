---
name: goal-traceability-validator
description: 验证GOAL的primary_us/source_us追溯链完整性，并校验sc_ref配对SC；source_vs仅可选横向校验。当GOAL创建完成后使用。
---

## goal-traceability-validator: GOAL追溯性验证

### 描述
验证verification/*/goal.md中每个GOAL都有正确的primary_us/source_us/sc_ref字段，并能定位到对应的US与SC；若填写source_vs，则校验其指向现存的VS。避免追溯链断裂导致需求遗漏。

### 适用场景
- GOAL创建完成后立即检查
- Self-Reflection报告追溯链一致性
- CONSTRAINT验收前的链接检查

### 输入
- requirements/（所有US及其ID；或从registry中提取US清单）
- verification/*/goal.md（所有GOAL；🚨 禁止 `goals*.md` 聚合索引宿主）
- verification/*/sc.md（所有SC；用于校验sc_ref配对）
- design/（可选：当GOAL填写source_vs时，用于校验VS存在性）

### 输出
- 追溯链验证报告（markdown）
- 追溯链完整性百分比（如"100%, 所有GOAL都有primary_us/source_us/sc_ref"）
- 问题清单：
  - 缺失 primary_us/source_us 的GOAL
  - 缺失 sc_ref 的GOAL
  - sc_ref 指向不存在 SC 的GOAL
  - （可选）source_vs 指向不存在 VS 的GOAL
- 修复建议

### 执行策略
1. 从requirements/或registry提取所有US及其ID（格式：US-<SN>-NNN）
2. 扫描 verification/*/goal.md，检查每个GOAL的Front Matter：primary_us/source_us/sc_ref
3. 校验 primary_us/source_us 格式正确且能定位到现存US（如可定位）
4. 校验 sc_ref 格式正确且能定位到现存SC（从 verification/*/sc.md 的Front Matter提取）
5. （可选）若GOAL填写source_vs：校验格式与存在性（从design/提取VS-<SN>-NNN）
6. 生成验证报告、问题清单与最小修复建议

### 价值
- **SPEC组织**: 防止追溯链断裂，确保需求完整性
- **PM/BA**: 验证GOAL与需求映射的准确性
- **Dev**: 清晰的需求链接，避免理解偏差

### 验收标准
- 所有GOAL都有primary_us/source_us/sc_ref字段
- 所有sc_ref引用有效的SC
- （可选）若存在source_vs，则引用有效的VS
