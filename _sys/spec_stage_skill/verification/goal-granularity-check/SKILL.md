---
name: goal-granularity-check
description: 确保GOAL粒度合理，不过粗或过细。当GOAL创建完成后使用，确保GOAL符合单一职责原则。
---

## goal-granularity-check: GOAL粒度检查

### 描述
检查verification/*/goal.md中所有GOAL的粒度（granularity），确保GOAL不过粗（能分解）也不过细（无意义）。

### 适用场景
- GOAL创建初期，验证粒度合理性
- Self-Reflection中定期审视GOAL颗粒度
- **CONSTRAINT验收前**: 检查GOAL粒度是否符合CRAFT标准

### 输入
- verification/*/goal.md（所有GOAL；🚨 禁止 `goals*.md` 聚合索引宿主）
- verification/*/sc.md（对应的SC；禁止 verification_scenarios*.md 旧聚合宿主）
- design/architecture.md（模块划分）
- 当前级别（L1/L2/L3）

### 输出
- GOAL粒度分析报告（markdown）
- 粗粒度问题清单（可进一步分解的GOAL）
- 细粒度问题清单（无实质意义的GOAL）
- 粒度评分（% 合理）
- 重构建议

### 执行策略
1. 读取 verification/*/goal.md 中所有GOAL（每文件1个GOAL block）
2. 对每个GOAL，检查以下指标：
   - **可分解性**: 是否可进一步分解成多个独立GOAL？
     - 可分解 → 过粗（标记为问题）
   - **有界性**: GOAL范围是否清晰？
     - 模糊 → 可能过粗
   - **Scenario数量（来自配对SC）**: 对应的 SC 中包含多少个 `### Scenario:`？
     - 定位方式：优先取同一 slice_dir 内的 `verification/*/sc.md`；或用 GOAL Front Matter 的 `sc_ref: SC-<SN>-<NNN>` 定位 SC（按 SC.id）
     - 若 sc_ref 缺失/无法定位SC → 视为缺口（优先修复配对关系）
   - **复杂度**: 估算实现难度
     - 很高 → 可能过粗
3. 对粗粒度GOAL提出分解建议
4. 对细粒度GOAL提出合并建议
5. 生成重构方案

### 价值
- **Dev**: 合理的GOAL粒度，便于TDD实施
- **QA**: 清晰的GOAL范围，便于SC编写
- **Architecture**: GOAL与模块对应关系清晰

### 验收标准（CRAFT标准）
| 级别 | 过粗标准 | 过细标准 | 最佳粒度 |
|------|--------|--------|--------|
| L1 | 可分解3个+ | 场景明显少于验收检查点（US/AC 或 GOAL 验收准则） | 3-5个Scenario（以Coverage完整性为准） |
| L2 | 可分解2个+ | 场景明显少于验收检查点（US/AC 或 GOAL 验收准则） | 4-6个Scenario（以Coverage完整性为准） |
| L3 | 可分解2个+ | 场景明显少于验收检查点（US/AC 或 GOAL 验收准则） | 6-10个Scenario（以Coverage+四维度为准） |
