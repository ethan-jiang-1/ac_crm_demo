# exec_spec_sub_plan.md

> SUBPLAN_KEY: SLICE:VS-SALE-001

## 元信息
- Summary: 实现销售漏斗管理系统，包括商机CRUD与阶段推进、漏斗视图与转化率分析、AI业绩预测、智能跟进提醒
- Confidence Threshold: 0.85
- SubPlan Type: SLICE
- Primary Goal: GOAL-SALE-001
- Slice ID: VS-SALE-001
- Estimated Rounds: 5-6

## 📚 必读文档
- `spec/verification/VS-SALE-001/goal.md` (GOAL-SALE-001)
- `spec/verification/VS-SALE-001/sc.md` (SC-SALE-001)
- `spec/requirements/user_stories_sale.md` (US-SALE-001, US-SALE-002, US-SALE-003)
- `spec/requirements/acceptance_criteria_sale.md` (AC-SALE-001~005)
- `_sys/agentic_coding/principles/ExecSpec_Principles_SubPlan_Slice.md`

## Goal（目标）
- What: 构建完整的销售漏斗管理系统，支持商机全流程管理、漏斗可视化分析、AI业绩预测、智能跟进提醒
- Why: 销售过程缺乏系统化管理导致商机状态不清晰、跟进混乱、丢单率高，管理层无法准确掌握销售进展
- Boundary / Out of Scope:
  - 交付实施流程（在范围外）
  - 合同管理（在范围外）
  - 订单履约（在范围外）

## Strategy（手段）
- Strategy Summary:
  1. 实现商机状态机工作流（线索→需求确认→方案→报价→谈判→签约/丢单）
  2. 构建漏斗统计聚合查询（各阶段数量、金额、转化率、平均停留天数）
  3. 集成AI预测模型（调用ai-service进行业绩预测）
  4. 实现跟进提醒机制（每日待办、逾期预警、商机停滞预警）
- Key Decisions / Constraints:
  - 销售阶段可配置（支持自定义阶段名称和必填项）
  - AI预测需要至少3个月历史数据才能准确预测
  - 漏斗统计量大时需考虑性能优化
  - 提醒推送支持系统消息、邮件、企业微信多渠道
- Integration Points:
  - 客户管理系统（获取客户信息）
  - 用户权限系统（团队成员权限控制）
  - AI服务（ai-service，业绩预测接口）
  - 通知服务（邮件/企业微信推送）

### Shared Decisions Impact
- Impact: REQUESTED
- Decision Requests (if any):
  - 销售阶段定义：标准6阶段（线索→需求确认→方案→报价→谈判→签约/丢单）
  - AI预测阈值：历史数据<3个月时使用团队平均水平
- Risks & Recovery Signals:
  - 风险：AI预测准确性不足
  - 恢复信号：AC-SALE-004 验证时预测误差>30%，降低置信度显示并提示数据不足
  - 风险：漏斗统计性能问题
  - 恢复信号：大数据量查询超时（>5秒）时启用缓存机制

## Acceptance（验收）
- DoD (Pass):
  - ✅ 所有AC-SALE-001~005验收标准通过
  - ✅ 单元测试覆盖率 ≥ 70%
  - ✅ 漏斗统计计算准确
  - ✅ AI预测功能可用（置信度显示）
  - ✅ 提醒推送及时
- Failure Signals:
  - 商机阶段推进失败或状态不一致
  - 漏斗统计数据错误
  - AI预测功能不可用或置信度计算错误
  - 提醒通知延迟或遗漏
- Evidence Shape:
  - 测试报告（单元测试覆盖率截图）
  - 漏斗视图截图
  - AI预测功能录屏
  - 提醒通知测试记录

## User Story (expanded)
- Source: `spec/requirements/user_stories_sale.md` (US-SALE-001, US-SALE-002, US-SALE-003)
- NOTE: expanded = full verbatim blocks (no summary); Source-only is FAIL.
- Snapshot (full blocks, keep original order; one block per US):

---
id: US-SALE-001
sn: SALE
---

## US-SALE-001: 商机漏斗管理

**业务背景**：
销售过程缺乏系统化管理，商机状态不清晰，导致跟进混乱、丢单率高。管理层无法准确掌握销售进展。

**As a** 销售代表  
**I want** 管理商机从线索到签约的全流程  
**So that** 系统化管理销售机会，提高转化率

**INVEST 六维度评估**：
- **Independent（独立）**: 漏斗管理功能独立
- **Negotiable（可协商）**: 销售阶段可配置
- **Valuable（有价值）**: 标准化销售流程，提升管理水平
- **Estimable（可估算）**: 规模 M，2周左右
- **Small（小）**: 核心阶段推进功能
- **Testable（可测试）**: 通过 AC-SALE-001~002 验证

**规模**: M  
**依赖**: US-CUST-001（需客户基础）  
**相关 AC**: AC-SALE-001, AC-SALE-002

---

---
id: US-SALE-002
sn: SALE
---

## US-SALE-002: 销售预测与漏斗分析

**业务背景**：
销售主管难以准确预测业绩，无法提前发现业绩缺口。缺乏数据支持的决策往往滞后且被动。

**As a** 销售主管  
**I want** 查看团队销售漏斗和AI预测业绩  
**So that** 了解业绩缺口，调整销售策略和资源分配

**INVEST 六维度评估**：
- **Independent（独立）**: 分析功能基于已有数据
- **Negotiable（可协商）**: 预测模型和展示维度可调整
- **Valuable（有价值）**: 数据驱动决策，提前发现问题
- **Estimable（可估算）**: 规模 L，需2-3周（含AI模型）
- **Small（小）**: 聚焦预测和漏斗展示
- **Testable（可测试）**: 通过 AC-SALE-003~004 验证

**规模**: L  
**依赖**: US-SALE-001（需商机数据积累）  
**相关 AC**: AC-SALE-003, AC-SALE-004

---

---
id: US-SALE-003
sn: SALE
---

## US-SALE-003: 团队协作与跟进提醒

**业务背景**：
销售日常工作繁忙，容易遗漏客户跟进。缺乏系统提醒导致客户跟进不及时，影响客户满意度和成交率。

**As a** 销售代表  
**I want** 接收AI智能提醒（今日待跟进客户、逾期商机）  
**So that** 及时跟进关键客户，避免遗漏

**INVEST 六维度评估**：
- **Independent（独立）**: 提醒功能相对独立
- **Negotiable（可协商）**: 提醒规则和渠道可配置
- **Valuable（有价值）**: 减少遗漏，提升客户满意度
- **Estimable（可估算）**: 规模 M，1-2周
- **Small（小）**: 提醒功能单一聚焦
- **Testable（可测试）**: 通过 AC-SALE-005 验证

**规模**: M  
**依赖**: US-SALE-001（需商机数据）  
**相关 AC**: AC-SALE-005

---

## Acceptance Criteria (expanded)
- Source: `spec/requirements/acceptance_criteria_sale.md` (AC-SALE-001~005)
- NOTE: expanded = full verbatim AC list; Source-only is FAIL.
- Snapshot (full list, keep original numbering and grouping):

---
id: AC-SALE-001
sn: SALE
source_us: US-SALE-001
---

## AC-SALE-001: 商机阶段推进

**Given** 销售代表创建了新商机
**When** 完成当前阶段必填信息并点击"推进到下一阶段"
**Then** 系统验证必填项完整，商机进入下一阶段，并记录推进时间和操作人

**And** 异常场景 - 必填项缺失:
**Given** 销售代表尝试将商机从"需求确认"推进到"方案"，但未填写"需求描述"
**When** 点击推进按钮
**Then** 系统提示"请完善需求描述后再推进"，商机保持在当前阶段

---

## AC-SALE-002: 丢单原因记录与分析

**Given** 销售代表确认商机已丢单
**When** 标记商机为"已关闭-丢单"并选择丢单原因
**Then** 系统要求选择/填写：丢单原因（价格/功能/竞品/客户取消等）、竞品名称（如适用）、改进建议

---

## AC-SALE-003: 销售漏斗视图

**Given** 销售主管查看团队销售漏斗
**When** 进入漏斗分析页面
**Then** 系统展示：各阶段商机数量、各阶段商机总金额、阶段转化率、平均停留天数

---

## AC-SALE-004: AI业绩预测准确性

**Given** 当前漏斗中有20个活跃商机，历史数据已积累6个月
**When** 系统运行AI预测模型
**Then** 生成本月/本季度预测业绩，并显示置信区间

**And** 边界条件 - 新销售预测:
**Given** 某销售代表入职不到1个月，历史数据极少
**When** 预测该销售本月业绩
**Then** 系统标记"数据不足，参考团队平均水平"，并给出保守估计

---

## AC-SALE-005: AI智能跟进提醒

**Given** 今天是工作日早上9点
**When** 销售代表打开系统或查看企业微信
**Then** 系统推送"今日待办"：今日需联系的客户列表（按优先级排序）

**And** 正常场景 - 逾期预警:
**Given** 某客户已7天未跟进
**When** 销售代表查看客户列表
**Then** 该客户名称标红显示，并提示"已7天未跟进，建议今日联系"

**And** 正常场景 - 商机停滞预警:
**Given** 某商机在"报价"阶段已停留15天（超过平均10天）
**When** 系统每日检查商机状态
**Then** 推送预警给销售代表和主管："XX商机停滞，建议主动推进"

## Scenario Collection (expanded)
- Source: `spec/verification/VS-SALE-001/sc.md` (SC-SALE-001)
- NOTE: expanded = full verbatim scenarios; Source-only is FAIL.
- Snapshot (full block, keep original headings/format; paste verbatim):

---
id: SC-SALE-001
sn: SALE
slice_id: VS-SALE-001
primary_us: US-SALE-001
source_us:
  - US-SALE-001
  - US-SALE-002
  - US-SALE-003
---

# Scenario Collection - 销售漏斗场景

> 📝 **文档状态**: INITIAL_DRAFT  
> **对应 GOAL**: [GOAL-SALE-001](./goal.md)  
> **主 US**: US-SALE-001  
> **来源 US**: US-SALE-001, US-SALE-002, US-SALE-003

---

## Scenarios

### Scenario: 商机创建与推进

**Given** 销售代表已登录系统  
**And** 销售代表选择了一个客户  
**When** 销售代表创建新商机并填写基本信息  
**And** 将商机从"线索"阶段推进到"需求确认"阶段  
**Then** 系统应保存商机数据  
**And** 应记录阶段历史  
**And** 漏斗统计应更新

---

### Scenario: 漏斗视图查询

**Given** 主管已登录系统  
**And** 团队有多个阶段的商机数据  
**When** 主管查看团队漏斗视图  
**Then** 应显示各阶段商机数量  
**And** 应显示各阶段商机金额汇总  
**And** 应计算并显示阶段转化率  
**And** 应支持按时间段筛选

---

### Scenario: AI业绩预测

**Given** 当前漏斗有足够的历史数据  
**When** 系统每月初自动生成预测  
**Then** 应预测本月成交额  
**And** 应显示预测置信度  
**And** 应提供关键因素分析

---

### Scenario: 跟进提醒

**Given** 有商机超过N天未跟进  
**When** 系统执行每日提醒检查  
**Then** 应生成系统消息提醒  
**And** 应发送邮件/企业微信通知  
**And** 仪表盘应标红提示

---

### Scenario: 丢单分析

**Given** 销售代表将商机标记为丢单  
**When** 销售代表选择丢单原因并确认  
**Then** 系统应记录丢单原因  
**And** 应更新丢单率统计  
**And** 应生成丢单分析报告

---

## Exception Scenarios

### Scenario: AI预测准确率验证

**Given** 使用历史3个月数据进行回测  
**When** 系统执行预测准确性评估  
**Then** 预测误差应小于30%  
**And** 置信度应与实际准确率正相关

---

## Coverage (AC/DoD → Scenario)

| AC/DoD 条目 | 覆盖场景 |
|-------------|----------|
| 标准销售阶段推进 | 商机创建与推进 |
| 阶段推进记录 | 商机创建与推进 |
| 漏斗视图 | 漏斗视图查询 |
| 转化率分析 | 漏斗视图查询 |
| AI业绩预测 | AI业绩预测 |
| 每日待办提醒 | 跟进提醒 |
| 逾期预警 | 跟进提醒 |
| 丢单原因分析 | 丢单分析 |

---

*最后更新: 2026-02-05*

## Runnable Demo Gate
- Run:
  1. 启动后端服务: `cd backend && uvicorn main:app --reload`
  2. 启动前端服务: `cd frontend && npm run dev`
  3. 登录系统并进入"销售漏斗"模块
  4. 创建商机：选择客户 → 填写商机信息 → 保存
  5. 推进商机：点击"推进" → 填写阶段信息 → 确认
  6. 查看漏斗：进入漏斗视图 → 查看各阶段统计
  7. 查看AI预测：进入预测页面 → 查看本月/本季度预测
- Observe:
  - 商机阶段推进是否正常
  - 漏斗统计是否准确
  - AI预测是否显示置信度
  - 提醒通知是否正常推送
- Evidence: 录屏保存到 `exec_evidence.md`

## SSOT Backfill
- Backfill Facts: 无待回填事项

## GOAL_COVERAGE + 注释指引
- primary_us: US-SALE-001
- source_us: US-SALE-001, US-SALE-002, US-SALE-003
- sc_ref: SC-SALE-001
- (optional) source_vs: VS-SALE-001
- (optional) upstream_us: US-CUST-001

## Code Trace Guidance
- Use `GOAL/TRACE` Canonical Block from below; place in file header (top ~30 lines).
- Tie comments to `primary_us/source_us/sc_ref` and this slice `GOAL`.
- Before Round 1, run DRY guard; if `NO_DELTA`, do not change code (record-only).
- Traceability Contract below is SSOT; markers must be derived from it.

## Code Trace（Execution Phase｜执行期）
- Core files:
  - `backend/app/models/opportunity.py`
  - `backend/app/services/opportunity_service.py`
  - `backend/app/services/funnel_service.py`
  - `backend/app/services/ai_prediction_service.py`
  - `backend/app/services/reminder_service.py`
  - `backend/app/api/v1/opportunity.py`
  - `backend/app/api/v1/funnel.py`
  - `frontend/src/pages/Sales/OpportunityBoard.tsx`
  - `frontend/src/pages/Sales/FunnelView.tsx`
  - `frontend/src/pages/Sales/PredictionView.tsx`

- Canonical Block (Single-goal):
```python
# GOAL/TRACE: GOAL-SALE-001 | VS-SALE-001 | US-SALE-001,US-SALE-002,US-SALE-003 | SC-SALE-001
# Primary: US-SALE-001
# Slice: VS-SALE-001
# Target Files: opportunity_service.py, funnel_service.py, ai_prediction_service.py, reminder_service.py
```

### Traceability Contract (Required)
- SUBPLAN_REF: `_exec_specs/_current/_subplans_slices/VS-SALE-001/exec_spec_sub_plan.md`
- US_LIST: US-SALE-001, US-SALE-002, US-SALE-003
- AC_LIST: AC-SALE-001, AC-SALE-002, AC-SALE-003, AC-SALE-004, AC-SALE-005
- GOAL_ID: GOAL-SALE-001
- SC_REF: SC-SALE-001
- SLICE_ID: VS-SALE-001
- TARGET_FILES:
  - `backend/app/models/opportunity.py`
  - `backend/app/services/opportunity_service.py`
  - `backend/app/services/funnel_service.py`
  - `backend/app/services/ai_prediction_service.py`
  - `backend/app/services/reminder_service.py`
  - `backend/app/api/v1/opportunity.py`
  - `backend/app/api/v1/funnel.py`
  - `frontend/src/pages/Sales/OpportunityBoard.tsx`
  - `frontend/src/pages/Sales/FunnelView.tsx`
  - `frontend/src/pages/Sales/PredictionView.tsx`

## Runtime Variables Binding（Execution Phase｜执行期）
> Keys must match AICTXT `Config Contract (Env Vars)` via Dashboard `EFFECTIVE_POLICY`（若 AICTXT 写 `NO_DEDICATED_PORTS`，在此说明"复用系统端口/外部配置"，不要自造变量）
- Reference: `spec/ai_context/AICTXT.md`
- Policy Notes (from AICTXT, if any): 复用系统端口配置，无专用端口需求；AI服务调用复用ai-service配置
- Policy Actions Table（覆写 AICTXT 表中每个 key，包括 `NO_DEDICATED_PORTS` Sentinel）:
  | AICTXT Key | Action | Rationale / Evidence Pointer |
  |------------|--------|------------------------------|
  | NO_DEDICATED_PORTS | 复用系统默认端口（前端3000，后端8000） | 销售漏斗系统无特殊端口需求 |
  | DB_CONNECTION | 复用PostgreSQL默认连接 | 数据存储复用主数据库 |
  | AI_SERVICE_URL | 调用ai-service进行业绩预测 | 复用AI服务统一配置 |
  | NOTIFICATION_SERVICE | 调用通知服务推送提醒 | 复用通知服务统一配置 |

## Code Size Gate（Execution Phase｜执行期）
- `>600` 评估：YES（AI预测服务较复杂）
- `>800` 必须分拆：NO（预计600-800行）

## SubPlan 启动协议（Execution Phase｜执行期）⭐ SUBPLAN_START_PROTOCOL
- 未提交变更收尾提交（如可提交）：检查Git状态，提交未保存变更
- 既有实现 delta 自检（DRY 守卫）：
  - 检查 `backend/app/models/opportunity.py` 是否存在
  - 检查 `backend/app/services/opportunity_service.py` 是否存在
  - 检查 `backend/app/services/funnel_service.py` 是否存在
  - 检查 `backend/app/services/ai_prediction_service.py` 是否存在
  - 检查 `backend/app/services/reminder_service.py` 是否存在
  - 如无既有实现 → 标记为 NEW_IMPLEMENTATION
  - 如有既有实现 → 对比功能差异，列出保留/新增/移除差值
- Dashboard Start 记录：
  - 在 `_exec_specs/_current/work_items.md` 添加条目：
    - `[START] VS-SALE-001: 销售漏斗系统实现 | Status: IN_PROGRESS | Started: {{date}}`

## Round 计划
- Round 1: 基础架构搭建 - 创建数据模型（Opportunity, OpportunityStageHistory, FunnelStats），数据库迁移
- Round 2: 商机服务层 - 实现 OpportunityService（商机CRUD、阶段推进、必填项验证）
- Round 3: 漏斗分析服务 - 实现 FunnelService（漏斗统计、转化率计算、阶段停留时间）
- Round 4: AI预测与提醒 - 实现 AIPredictionService（调用ai-service预测业绩）、ReminderService（跟进提醒逻辑）
- Round 5: API与前端 - 实现 RESTful API、商机看板、漏斗视图、预测页面
- Round 6: 验收与优化 - AI预测准确性验证、边界测试、Demo验证

## 交付工件 × Evidence（推荐，初始预期）
- 后端数据模型代码 → `backend/app/models/opportunity.py`
- 商机服务实现 → `backend/app/services/opportunity_service.py`
- 漏斗分析服务 → `backend/app/services/funnel_service.py`
- AI预测服务 → `backend/app/services/ai_prediction_service.py`
- 提醒服务 → `backend/app/services/reminder_service.py`
- RESTful API 实现 → `backend/app/api/v1/opportunity.py`, `backend/app/api/v1/funnel.py`
- 前端销售页面 → `frontend/src/pages/Sales/`
- 单元测试报告 → `exec_evidence.md` 中的测试覆盖率截图
- 功能演示录屏 → `exec_evidence.md` 中的Demo链接

## SubPlan 完结协议（Execution Phase｜执行期）⭐ SUBPLAN_COMPLETION_PROTOCOL
- DASHBOARD_UPDATE:
  - 在 `_exec_specs/_current/work_items.md` 更新条目：
    - `[DONE] VS-SALE-001: 销售漏斗系统实现 | Status: COMPLETED | Completed: {{date}}`
- TESTS:
  - 单元测试覆盖率 ≥ 70%（附覆盖率报告截图）
  - 所有AC-SALE-001~005验收标准通过（附测试记录）
- EVIDENCE:
  - 漏斗视图截图
  - AI预测功能录屏（显示置信度）
  - 提醒通知测试记录
- TRACEABILITY:
  - 所有核心文件头部包含 GOAL/TRACE Block
  - 测试文件包含对应US/AC引用注释
  - 证据记录于 `exec_evidence.md`
- NEXT:
  - 更新 `_exec_specs/_current/status.md` 标记 VS-SALE-001 完成
  - 通知主计划准备下一个Slice启动
