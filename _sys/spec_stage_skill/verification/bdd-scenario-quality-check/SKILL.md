---
name: bdd-scenario-quality-check
description: 检查Given-When-Then格式规范性，发现场景缺口，提供丰富建议。当BDD场景编写完成后使用，确保场景质量符合CRAFT标准。
---

## bdd-scenario-quality-check: BDD场景质量检查

### 描述
检查Given-When-Then格式规范性，发现BDD场景缺口，提供丰富建议。确保所有SC都符合CRAFT标准的Given-When-Then格式。

### 适用场景
- SC创建完成后
- Self-Reflection 报告场景质量时
- CONSTRAINT 验收前的质量检查

### 输入
- verification/*/sc.md（所有SC；禁止 verification_scenarios*.md 旧聚合宿主）
- verification/*/goal.md（GOAL清单；🚨 禁止 `goals*.md` 聚合索引宿主）
- 当前级别（L1/L2/L3）

### 输出
- BDD场景质量报告（markdown）
- 格式规范性得分（如"92%，23/25个场景格式正确"）
- 缺陷清单（格式错误、不完整、业务语言不清等）
- 场景缺口清单（哪些GOAL缺少对应SC）
- 丰富建议（如何改进场景描述）

### 执行策略
1. 扫描 `verification/*/sc.md` 提取所有 SC 文件
2. 验证每个 SC 文件满足最小结构门禁：包含 `## Scenarios`，且至少 1 个 `### Scenario:`
3. 检查“场景充分性（基于 US/AC）”：是否存在 `## Coverage (AC/DoD → Scenario)` 表，且验收检查点未遗漏（Coverage 完整性优先于固定数量）
4. 验证每个 `### Scenario:` 子块至少具备 1 行 Given、1 行 When、1 行 Then
5. 检查 Given/When/Then 是否遵循业务语言（不含代码）
6. 验证粒度（按每个 Scenario）：L1 不超过 3 步，L2 不超 5 步，L3 更灵活
7. 检查 Given-When-Then 链条逻辑是否通畅（按每个 Scenario）
7. 对照 GOAL 清单，发现缺失的 SC（以 GOAL Front Matter 的 `sc_ref` 为唯一配对 SSOT）
8. 生成质量报告和丰富建议

### 价值
- **SPEC组织**: 提早发现场景格式/内容问题，避免验收反复
- **QA**: 清晰的测试场景描述，易于转换为自动化
- **Dev**: 理解测试意图，TDD实施更精准

### 验收标准
- Given/When/Then 三要素完整
- 业务语言清晰（无代码）
- 场景粒度适当
- 逻辑链条通畅
- 每个GOAL都有对应SC
