---
name: test-pyramid-advisor
description: 分析unit/integration/e2e测试分配比例，建议60/30/10比例平衡。当AICTXT/测试策略确定后使用，优化测试执行效率和覆盖质量。
---

## test-pyramid-advisor: 测试金字塔建议

### 描述
分析unit/integration/e2e测试的当前分配比例，对标CRAFT标准建议调整，确保测试金字塔比例合理。

### 适用场景
- 创建/完善 AICTXT（如 `aictxt.md`，含 Verification Organization/Mapping 固定结构）时
- Self-Reflection 分析测试粒度时
- CONSTRAINT 验收前的结构检查

### 输入
- AICTXT artifact host file（如 `aictxt.md`，包含验证策略与质量门禁口径；含 Verification Organization/Mapping 固定结构）
- verification/*/sc.md（所有测试场景集合；禁止 verification_scenarios*.md 旧聚合宿主）
- verification/*/goal.md（用于定位关键业务GOAL与其对应SC；🚨 禁止 `goals*.md` 聚合索引宿主）
- 当前级别（L1/L2/L3）

### 输出
- 测试金字塔分析结论（写回 AICTXT；可附带一份临时报告到 `{项目根目录}/_reports/_*.md`（报告）或 `{项目根目录}/_temp/_*.md`（草稿）如需，但不作为宿主文件）
- 当前分配比例（如"unit:55%, integration:30%, e2e:15%"）
- 对标标准比例：L1(60/30/10), L2(70/20/10), L3(70/20/10)
- 失衡诊断和调整建议
- 关键路径建议（哪些SC应作为unit/integration/e2e）

### 执行策略
1. 读取 AICTXT 的 `## Verification Organization` 与 `### Verification Mapping`（固定段落），提取 `Dimension → Primary Verification` 的映射
2. 读取 verification/*/goal.md（GOAL）与 verification/*/sc.md（SC），把关键业务路径映射到 Dimension（GOAL→SC 以 GOAL Front Matter 的 sc_ref 为 SSOT）
3. 对标 CRAFT 推荐比例（L1 60/30/10；L2/L3 70/20/10），给出“建议分配”与“偏差原因”
4. 输出最小可执行调整建议：
   - 哪些 SC 更适合 Unit（快、隔离、稳定）
   - 哪些 SC 需要 Integration（跨模块/跨进程边界）
   - 哪些 SC 作为 E2E（关键业务路径 + 最小数量）
5. 把结论写回 AICTXT（建议写入 `## Verification Organization` 下的一个小节；不要新建旧 TS 宿主文件）

### 价值
- **SPEC组织**: 确保测试金字塔比例合理，优化测试成本
- **PM**: 理解测试投入分配，评估测试时间
- **Dev**: 清晰的各层级测试策略，提升TDD效率

### 验收标准（CRAFT标准）
| 级别 | Unit | Integration | E2E |
|------|------|-------------|-----|
| L1 | 60% | 30% | 10% |
| L2 | 70% | 20% | 10% |
| L3 | 70% | 20% | 10% |
