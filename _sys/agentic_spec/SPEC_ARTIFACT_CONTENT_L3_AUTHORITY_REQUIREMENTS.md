# SPEC Artifact 内容规范 L3-REQUIREMENTS 级权威定义

> 🔗 **核心概念见**: SPEC_ARTIFACT_CONTENT_CORE_CONCEPTS.md（语义职责、核心元素、双向工程）
> 📋 **文档定位**: L3-RIGOROUS REQUIREMENTS阶段内容深度要求 - 企业级完整性，审计级追溯
> 🎯 **职责边界**: CORE定义"是什么"，L3定义"L3级别怎么写"（企业级规则）
> 🔗 **相关文档**: L3_AUTHORITY_DESIGN.md（DESIGN阶段）、L3_AUTHORITY_VERIFICATION.md（VERIFICATION阶段）
> 📁 **文档组织说明**: CONTENT_AUTHORITY采用拆分式组织（9个文件 = 3 Level × 3 Stage），便于按阶段加载。详见 README.md "AUTHORITY文档组织策略"

---

## 1. L3-REQUIREMENTS 内容深度策略

### 1.1 核心原则

**企业级完整性**:
- 完整业务分析和决策记录
- 审计级追溯链（depth=3+）
- 性能/安全/合规全覆盖

**L3-RIGOROUS REQUIREMENTS 内容要求**:
- **US**: 包含业务背景、业务影响分析、合规要求、依赖关系
- **AC**: 覆盖正常+异常+边界+性能+审计场景（5-8个）
- **NFR**: 详细约束定义、验证方法、监控指标、合规映射

---

## 2. REQUIREMENTS Artifact 内容深度要求

> 📌 **语义职责**: 见 CORE_CONCEPTS.md Section 2.1
> 📌 **双向工程**: 见 CORE_CONCEPTS.md Section 3

### 2.1 REQUIREMENTS Artifacts 内容规范

> 🔗 **语义职责**: 见 `SPEC_ARTIFACT_CONTENT_CORE_CONCEPTS.md` Section 2.1

> 📌 **追溯链字段说明**:
> - **追溯主链**: 通过`source_*`字段建立的纵向派生链路
>   - 验收线: `US → AC` (验收标准从需求派生)
>   - 价值主线: `US → VS → GOAL/SC` (设计→实现的价值流)
> - **引用关系**: 通过`related_*`字段建立的横向关联网络
>
> **详细定义**: 见 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 4.4

#### 2.1.1 US (User Story) 内容规范

> 🔗 **Front Matter字段规范**: 见 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 4.2-4.3 (追溯链字段与语义)
>
> 📝 **本节职责**: 定义L3级别的Front Matter内容填写要求（字段值如何组织、必填/可选约束）

**📚 继承基础要求**:
> - **L1基础要求**: 见 `SPEC_ARTIFACT_CONTENT_L1_AUTHORITY_REQUIREMENTS.md` Section 2.1.1
> - **L2增强要求**: 见 `SPEC_ARTIFACT_CONTENT_L2_AUTHORITY_REQUIREMENTS.md` Section 2.1.1

**L3审计级增强要求** (在L1/L2基础上):
- **合规性要求**: 如涉及GDPR/SOX等，必须明确说明
- **业务影响分析**: 对其他业务/系统的影响评估
- **审计级追溯**: 完整的决策历史和理由

**Front Matter要求**:
```yaml
---
id: US-{SN}-NNN
sn: {SN}
source_us: US-{PARENT_SN}-NNN
related_ac: [...]
---
```

#### 2.1.2 AC (Acceptance Criteria) 内容规范

> 🔗 **Front Matter字段规范**: 见 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 4.2-4.3 (追溯链字段与语义)
>
> 📝 **本节职责**: 定义L3级别的Front Matter内容填写要求（字段值如何组织、必填/可选约束）

**📚 继承基础要求**:
> - **L1基础要求**: 见 `SPEC_ARTIFACT_CONTENT_L1_AUTHORITY_REQUIREMENTS.md` Section 2.1.2
> - **L2增强要求**: 见 `SPEC_ARTIFACT_CONTENT_L2_AUTHORITY_REQUIREMENTS.md` Section 2.1.2

**L3审计级增强要求** (在L1/L2基础上):
- **审计级覆盖**: 正常+异常+边界+性能+安全场景
- **可追溯性**: 每个场景追溯到具体US需求

#### 2.1.3 NFR (Non-Functional Requirements) 内容规范

> 🔗 **Front Matter字段规范**: 见 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 4.2-4.3 (追溯链字段与语义)
>
> 📝 **本节职责**: 定义L3级别的Front Matter内容填写要求（字段值如何组织、必填/可选约束）

**📚 继承基础要求**:
> - **L1基础要求**: 见 `SPEC_ARTIFACT_CONTENT_L1_AUTHORITY_REQUIREMENTS.md` Section 2.1.3
> - **L2增强要求**: 见 `SPEC_ARTIFACT_CONTENT_L2_AUTHORITY_REQUIREMENTS.md` Section 2.1.3

**L3审计级增强要求** (在L1/L2基础上):
- **量化标准**: 必须给出明确指标（P95<200ms, 99.9%可用性）
- **合规映射**: 明确对应的合规要求（如GDPR Article 32）


## 3. L3-REQUIREMENTS 典型示例

（示例内容可根据需要补充）

---

## 4. L3-REQUIREMENTS 质量验收总览

| Artifact | 核心检查点 | 通过标准 |
|----------|----------|---------|
| US | 背景3-5句 + AC≥5 + 影响分析 + 合规标注 | 4/4通过 |
| AC | 五类场景 + 性能量化 + 审计要求 | 3/3通过 |
| NFR | 量化明确 + 监控指标 + 合规映射 | 3/3通过 |

---

## 5. L3-REQUIREMENTS 常见错误速查

| 错误类型 | 错误示例 | 正确做法 |
|---------|---------|---------|
| US缺合规性 | 只有业务需求 | 必须说明合规要求（GDPR/SOC2等） |
| AC缺审计点 | 只有功能验证 | 必须包含审计点（谁/何时/做了什么） |
| NFR缺监控指标 | "性能要好" | "响应时间<200ms，监控: P95延迟" |
