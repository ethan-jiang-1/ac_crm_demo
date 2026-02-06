# exec_spec_sub_plan.md

> SUBPLAN_KEY: SLICE:VS-QUOT-001

## 元信息
- Summary: 实现灵活收费模型配置与智能报价生成系统，支持一次性采购、SaaS订阅、用量计费及混合模式
- Confidence Threshold: 0.85
- SubPlan Type: SLICE
- Primary Goal: GOAL-QUOT-001
- Slice ID: VS-QUOT-001
- Estimated Rounds: 5-6

## 📚 必读文档
- `spec/verification/VS-QUOT-001/goal.md` (GOAL-QUOT-001)
- `spec/verification/VS-QUOT-001/sc.md` (SC-QUOT-001)
- `spec/requirements/user_stories_quot.md` (US-QUOT-001, US-QUOT-002)
- `spec/requirements/acceptance_criteria_quot.md` (AC-QUOT-001~006)
- `_sys/agentic_coding/principles/ExecSpec_Principles_SubPlan_Slice.md`

## Goal（目标）
- What: 构建完整的报价收费系统，包括收费模型配置引擎、智能报价单生成器、PDF导出与在线分享功能
- Why: 销售现场为客户报价时手工计算容易出错且效率低，缺乏标准化报价单格式影响公司专业形象
- Boundary / Out of Scope: 
  - 财务结算/开票系统（在范围外）
  - 合同签署流程（在范围外）
  - 支付网关集成（在范围外）

## Strategy（手段）
- Strategy Summary: 
  1. 构建可扩展的收费模型引擎（一次性/订阅/用量/混合四种模式）
  2. 实现价格计算服务（支持折扣、税费、阶梯定价）
  3. 开发报价单生成与PDF导出功能
  4. 实现加密分享链接机制
- Key Decisions / Constraints:
  - 收费模型配置需要支持多级阶梯定价
  - PDF生成性能要求 < 3秒
  - 分享链接需要设置有效期和访问权限控制
  - 报价版本需要完整历史记录
- Integration Points:
  - 产品管理系统（获取产品基础信息）
  - 客户管理系统（获取客户信息用于报价单）
  - 用户权限系统（管理员配置权限控制）

### Shared Decisions Impact
- Impact: NONE
- Decision Requests (if any): 无
- Risks & Recovery Signals:
  - 风险：阶梯定价计算复杂度高
  - 恢复信号：AC-QUOT-002 阶梯定价计算验证失败时，简化定价模型
  - 风险：PDF生成性能不达标
  - 恢复信号：超过3秒时启用异步生成+通知机制

## Acceptance（验收）
- DoD (Pass):
  - ✅ 所有AC-QUOT-001~006验收标准通过
  - ✅ 单元测试覆盖率 ≥ 70%
  - ✅ 收费模型计算准确率100%
  - ✅ PDF生成性能 < 3秒
  - ✅ 分享链接访问正常
- Failure Signals:
  - 价格计算错误或不一致
  - PDF生成超时或格式错乱
  - 分享链接无法访问或权限控制失效
- Evidence Shape:
  - 测试报告（单元测试覆盖率截图）
  - 报价单PDF样例文件
  - 分享链接功能录屏
  - 性能测试报告

## User Story (expanded)
- Source: `spec/requirements/user_stories_quot.md` (US-QUOT-001, US-QUOT-002)
- NOTE: expanded = full verbatim blocks (no summary); Source-only is FAIL.
- Snapshot (full blocks, keep original order; one block per US):

---
id: US-QUOT-001
sn: QUOT
---

## US-QUOT-001: 灵活收费模型配置

**业务背景**：
不同产品收费方式差异大（一次性采购、订阅制、按量计费），财务需要灵活配置收费规则以适应多样化销售需求。

**As a** 财务/管理员  
**I want** 配置多种收费模型（一次性采购、SaaS订阅、按用量计费、混合模式）  
**So that** 支持不同产品的多样化报价需求

**INVEST 六维度评估**：
- **Independent（独立）**: 收费模型配置独立
- **Negotiable（可协商）**: 支持的收费模式可扩展
- **Valuable（有价值）**: 满足复杂业务场景，减少手工计算
- **Estimable（可估算）**: 规模 L，需2-3周
- **Small（小）**: 核心聚焦收费规则配置
- **Testable（可测试）**: 通过 AC-QUOT-001~003 验证

**规模**: L  
**依赖**: US-PROD-001（需产品基础）  
**相关 AC**: AC-QUOT-001, AC-QUOT-002, AC-QUOT-003

---

---
id: US-QUOT-002
sn: QUOT
---

## US-QUOT-002: 智能报价生成

**业务背景**：
销售现场为客户报价时，手工计算容易出错且效率低。缺乏标准化的报价单格式影响公司专业形象。

**As a** 销售代表  
**I want** 选择产品组合后系统自动计算价格并生成专业报价单  
**So that** 现场快速响应客户需求，减少人工计算错误

**INVEST 六维度评估**：
- **Independent（独立）**: 报价生成功能相对独立
- **Negotiable（可协商）**: 报价单模板可定制
- **Valuable（有价值）**: 提升报价效率和准确性
- **Estimable（可估算）**: 规模 M，1-2周
- **Small（小）**: 单一报价生成功能
- **Testable（可测试）**: 通过 AC-QUOT-004~006 验证

**规模**: M  
**依赖**: US-QUOT-001（需收费模型配置）  
**相关 AC**: AC-QUOT-004, AC-QUOT-005, AC-QUOT-006

---

## Acceptance Criteria (expanded)
- Source: `spec/requirements/acceptance_criteria_quot.md` (AC-QUOT-001~006)
- NOTE: expanded = full verbatim AC list; Source-only is FAIL.
- Snapshot (full list, keep original numbering and grouping):

---
id: AC-QUOT-001
sn: QUOT
source_us: US-QUOT-001
---

## AC-QUOT-001: 一次性采购收费模型配置

**Given** 财务/管理员已登录并有权限
**When** 创建新产品并选择"一次性采购"收费类型
**Then** 系统允许配置：基础价格、标准折扣率、阶梯折扣策略（如满10万额外95折）

---

## AC-QUOT-002: SaaS订阅收费模型配置

**Given** 财务/管理员正在配置产品收费
**When** 选择"SaaS订阅"类型并设置计费维度
**Then** 系统支持：月/年订阅周期选择、按用户数分级定价、按功能模块组合定价

**And** 正常场景 - 用户数阶梯定价:
**Given** 配置某SaaS产品1-10用户单价500元/月，11-50用户单价400元/月
**When** 销售创建报价单选择25用户
**Then** 系统自动计算月费为 25 × 400 = 10,000元

---

## AC-QUOT-003: 用量计费模型配置

**Given** 产品需要按实际使用量计费
**When** 管理员选择"用量计费"类型
**Then** 系统支持配置：计费项（API调用/数据量/交易笔数）、单价、阶梯价格、封顶金额

---

## AC-QUOT-004: 混合模式收费计算

**Given** 某产品配置为"一次性采购 + SaaS订阅"混合模式（基础实施费 + 年费）
**When** 销售代表选择该产品并输入数量20用户
**Then** 系统自动计算：一次性实施费 + 首年订阅费 = 正确总价

**And** 边界条件 - 折扣叠加:
**Given** 混合模式下一次性部分有9折，订阅部分有95折
**When** 生成报价单
**Then** 系统分别计算两部分折扣后的价格，汇总显示明细

---

## AC-QUOT-005: 智能报价单生成

**Given** 销售代表已选择客户和产品组合
**When** 点击"生成报价单"按钮
**Then** 系统在3秒内生成专业格式报价单，包含：公司抬头、客户信息、产品明细及价格、有效期、条款说明

**And** 正常场景 - PDF导出:
**Given** 报价单已生成
**When** 点击"导出PDF"
**Then** 系统生成可下载的PDF文件，排版专业，包含公司Logo和签章区

**And** 正常场景 - 在线分享:
**Given** 报价单已生成
**When** 点击"分享链接"
**Then** 系统生成加密分享链接，客户可直接查看，无需登录

---

## AC-QUOT-006: 报价版本管理

**Given** 某客户报价已修改过3次
**When** 销售代表查看该报价历史
**Then** 系统展示完整版本列表：V1.0(初始)、V1.1(调整折扣)、V1.2(增加模块)，支持对比查看差异

**And** 异常场景 - 过期报价:
**Given** 报价单已设置有效期30天且已过期
**When** 客户点击分享链接查看
**Then** 系统显示"报价已过期，请联系销售获取最新报价"，并通知销售代表

## Scenario Collection (expanded)
- Source: `spec/verification/VS-QUOT-001/sc.md` (SC-QUOT-001)
- NOTE: expanded = full verbatim scenarios; Source-only is FAIL.
- Snapshot (full block, keep original headings/format; paste verbatim):

---
id: SC-QUOT-001
sn: QUOT
slice_id: VS-QUOT-001
primary_us: US-QUOT-001
source_us:
  - US-QUOT-001
  - US-QUOT-002
---

# Scenario Collection - 报价收费场景

> **对应 GOAL**: [GOAL-QUOT-001](./goal.md)  
> **主 US**: US-QUOT-001

---

## Scenarios

### Scenario: 创建一次性采购报价

**Given** 销售已选择客户和产品  
**When** 选择"一次性采购"收费模式并设置数量  
**Then** 系统应计算正确价格  
**And** 生成报价单草稿

---

### Scenario: 创建SaaS订阅报价

**Given** 销售已选择SaaS产品  
**When** 设置订阅周期（12个月）和用户数量（25人）  
**Then** 系统应按阶梯价格计算  
**And** 显示月费和年费

---

### Scenario: 混合模式报价计算

**Given** 产品配置为"实施费+订阅费"混合模式  
**When** 销售配置报价  
**Then** 系统应分别计算两部分费用  
**And** 汇总显示总价

---

### Scenario: 报价单PDF导出

**Given** 报价单已生成  
**When** 销售点击"导出PDF"  
**Then** 系统应生成PDF文件  
**And** 包含公司Logo和签章区

---

## Coverage (AC/DoD → Scenario)

| AC/DoD 条目 | 覆盖场景 |
|-------------|----------|
| 一次性采购收费 | 创建一次性采购报价 |
| SaaS订阅收费 | 创建SaaS订阅报价 |
| 混合模式收费 | 混合模式报价计算 |
| 报价单PDF导出 | 报价单PDF导出 |

---

*最后更新: 2026-02-05*

## Runnable Demo Gate
- Run: 
  1. 启动后端服务: `cd backend && uvicorn main:app --reload`
  2. 启动前端服务: `cd frontend && npm run dev`
  3. 登录系统并进入"报价管理"模块
  4. 创建新报价：选择客户 → 选择产品 → 配置收费模型 → 生成报价单
  5. 测试PDF导出和分享链接功能
- Observe:
  - 价格计算是否正确
  - PDF生成是否在3秒内完成
  - 分享链接是否可正常访问
- Evidence: 录屏保存到 `exec_evidence.md`

## SSOT Backfill
- Backfill Facts: 无待回填事项

## GOAL_COVERAGE + 注释指引
- primary_us: US-QUOT-001
- source_us: US-QUOT-001, US-QUOT-002
- sc_ref: SC-QUOT-001
- (optional) source_vs: VS-QUOT-001
- (optional) upstream_us: US-PROD-001

## Code Trace Guidance
- Use `GOAL/TRACE` Canonical Block from below; place in file header (top ~30 lines).
- Tie comments to `primary_us/source_us/sc_ref` and this slice `GOAL`.
- Before Round 1, run DRY guard; if `NO_DELTA`, do not change code (record-only).
- Traceability Contract below is SSOT; markers must be derived from it.

## Code Trace（Execution Phase｜执行期）
- Core files:
  - `backend/app/services/pricing_engine.py`
  - `backend/app/services/quotation_service.py`
  - `backend/app/models/quotation.py`
  - `backend/app/api/v1/quotation.py`
  - `frontend/src/pages/Quotation/QuotationCreate.tsx`
  - `frontend/src/pages/Quotation/QuotationDetail.tsx`
  - `frontend/src/services/quotationApi.ts`

- Canonical Block (Single-goal):
```python
# GOAL/TRACE: GOAL-QUOT-001 | VS-QUOT-001 | US-QUOT-001,US-QUOT-002 | SC-QUOT-001
# Primary: US-QUOT-001
# Slice: VS-QUOT-001
# Target Files: pricing_engine.py, quotation_service.py, quotation.py
```

### Traceability Contract (Required)
- SUBPLAN_REF: `_exec_specs/_current/_subplans_slices/VS-QUOT-001/exec_spec_sub_plan.md`
- US_LIST: US-QUOT-001, US-QUOT-002
- AC_LIST: AC-QUOT-001, AC-QUOT-002, AC-QUOT-003, AC-QUOT-004, AC-QUOT-005, AC-QUOT-006
- GOAL_ID: GOAL-QUOT-001
- SC_REF: SC-QUOT-001
- SLICE_ID: VS-QUOT-001
- TARGET_FILES:
  - `backend/app/services/pricing_engine.py`
  - `backend/app/services/quotation_service.py`
  - `backend/app/models/quotation.py`
  - `backend/app/api/v1/quotation.py`
  - `frontend/src/pages/Quotation/QuotationCreate.tsx`
  - `frontend/src/pages/Quotation/QuotationDetail.tsx`
  - `frontend/src/services/quotationApi.ts`

## Runtime Variables Binding（Execution Phase｜执行期）
> Keys must match AICTXT `Config Contract (Env Vars)` via Dashboard `EFFECTIVE_POLICY`（若 AICTXT 写 `NO_DEDICATED_PORTS`，在此说明"复用系统端口/外部配置"，不要自造变量）
- Reference: `spec/ai_context/AICTXT.md`
- Policy Notes (from AICTXT, if any): 复用系统端口配置，无专用端口需求
- Policy Actions Table（覆写 AICTXT 表中每个 key，包括 `NO_DEDICATED_PORTS` Sentinel）:
  | AICTXT Key | Action | Rationale / Evidence Pointer |
  |------------|--------|------------------------------|
  | NO_DEDICATED_PORTS | 复用系统默认端口（前端3000，后端8000） | 报价系统无特殊端口需求 |
  | DB_CONNECTION | 复用PostgreSQL默认连接 | 数据存储复用主数据库 |

## Code Size Gate（Execution Phase｜执行期）
- `>600` 评估：YES（收费模型引擎较复杂）
- `>800` 必须分拆：NO（预计500-700行）

## SubPlan 启动协议（Execution Phase｜执行期）⭐ SUBPLAN_START_PROTOCOL
- 未提交变更收尾提交（如可提交）：检查Git状态，提交未保存变更
- 既有实现 delta 自检（DRY 守卫）：
  - 检查 `backend/app/services/pricing_engine.py` 是否存在
  - 检查 `backend/app/services/quotation_service.py` 是否存在
  - 检查 `backend/app/models/quotation.py` 是否存在
  - 如无既有实现 → 标记为 NEW_IMPLEMENTATION
  - 如有既有实现 → 对比功能差异，列出保留/新增/移除差值
- Dashboard Start 记录：
  - 在 `_exec_specs/_current/work_items.md` 添加条目：
    - `[START] VS-QUOT-001: 报价收费系统实现 | Status: IN_PROGRESS | Started: {{date}}`

## Round 计划
- Round 1: 基础架构搭建 - 创建数据模型（Quotation, PricingModel, QuotationVersion），数据库迁移
- Round 2: 收费模型引擎 - 实现 PricingEngine 服务（一次性/订阅/用量/混合四种模式计算）
- Round 3: 报价服务层 - 实现 QuotationService（生成报价、价格计算、版本管理）
- Round 4: API 接口层 - 实现 RESTful API（创建报价、获取报价、导出PDF、分享链接）
- Round 5: 前端页面 - 报价创建页、报价详情页、收费模型配置向导
- Round 6: 验收与优化 - 性能优化（PDF生成<3秒）、边界测试、Demo验证

## 交付工件 × Evidence（推荐，初始预期）
- 后端数据模型代码 → `backend/app/models/quotation.py`
- 收费模型引擎服务 → `backend/app/services/pricing_engine.py`
- 报价服务实现 → `backend/app/services/quotation_service.py`
- RESTful API 实现 → `backend/app/api/v1/quotation.py`
- 前端报价页面 → `frontend/src/pages/Quotation/`
- 单元测试报告 → `exec_evidence.md` 中的测试覆盖率截图
- 功能演示录屏 → `exec_evidence.md` 中的Demo链接

## SubPlan 完结协议（Execution Phase｜执行期）⭐ SUBPLAN_COMPLETION_PROTOCOL
- DASHBOARD_UPDATE:
  - 在 `_exec_specs/_current/work_items.md` 更新条目：
    - `[DONE] VS-QUOT-001: 报价收费系统实现 | Status: COMPLETED | Completed: {{date}}`
- TESTS:
  - 单元测试覆盖率 ≥ 70%（附覆盖率报告截图）
  - 所有AC-QUOT-001~006验收标准通过（附测试记录）
- EVIDENCE:
  - 报价单PDF样例文件
  - 分享链接功能录屏
  - 性能测试报告（PDF生成<3秒）
- TRACEABILITY:
  - 所有核心文件头部包含 GOAL/TRACE Block
  - 测试文件包含对应US/AC引用注释
  - 证据记录于 `exec_evidence.md`
- NEXT:
  - 更新 `_exec_specs/_current/status.md` 标记 VS-QUOT-001 完成
  - 通知主计划准备下一个Slice启动
