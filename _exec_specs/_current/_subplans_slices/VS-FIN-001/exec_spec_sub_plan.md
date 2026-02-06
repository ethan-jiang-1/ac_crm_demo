# exec_spec_sub_plan.md

> SUBPLAN_KEY: SLICE:VS-FIN-001

## 元信息
- Summary: 实现财务应收系统 - 应收应付全景视图、回款计划与实际对比、智能回款提醒、催收任务跟踪功能
- Confidence Threshold: 75%
- SubPlan Type: SLICE
- Primary Goal: GOAL-FIN-001
- Slice ID: VS-FIN-001
- Estimated Rounds: 3-4

## 📚 必读文档
- `spec/verification/VS-FIN-001/goal.md` (GOAL-FIN-001)
- `spec/verification/VS-FIN-001/sc.md` (SC-FIN-001)
- `spec/requirements/user_stories_fin.md` (US-FIN-001, US-FIN-002)
- `spec/requirements/acceptance_criteria_fin.md` (AC-FIN-001~004)

## Goal（目标）
- What: 实现完整的财务应收系统，包括应收应付全景视图（多维度筛选）、回款计划与实际对比、智能回款提醒推送、催收任务跟踪记录功能
- Why: 财务需要掌握全公司现金流状况，但数据分散在不同系统，汇总困难；回款催收依赖手工跟进，缺乏系统提醒导致催收不及时
- Boundary / Out of Scope: 
  - In Scope: 应收总览仪表盘、回款计划报表、提醒通知、催收记录
  - Out of Scope: 成本核算、税务管理、付款审批流程

## Strategy（手段）
- Strategy Summary: 采用"数据聚合+报表展示+定时提醒+任务跟踪"四层架构。先实现应收全景视图（AC-FIN-001），再构建回款计划对比（AC-FIN-002），然后实现智能提醒（AC-FIN-003），最后完成催收跟踪（AC-FIN-004）
- Key Decisions / Constraints: 
  - 数据聚合采用后端汇总计算，前端图表展示
  - 回款提醒在到期前3天触发
  - 逾期7天未处理自动升级给主管
  - 催收记录包含：时间、方式、反馈、承诺回款日、下次跟进
- Integration Points: 
  - 依赖报价/订单数据（US-QUOT-002）
  - 与客户数据关联
  - 与风控预警系统（VS-RISK-001）共享催收数据
  - 与通知系统集成

### Shared Decisions Impact
- Impact: REQUESTED
- Decision Requests (if any):
  - 回款计划数据来源（手动录入还是从订单自动计算）
  - 提醒推送渠道（邮件/系统消息/企业微信）
  - 催收升级是否联动风控预警
- Risks & Recovery Signals: 
  - 风险：订单数据不完整导致应收计算不准 → 恢复信号：增加数据校验和缺失提示
  - 风险：提醒过于频繁导致用户疲劳 → 恢复信号：增加提醒频率配置

## Acceptance（验收）
- DoD (Pass): 
  - 单元测试覆盖率 ≥ 70%
  - 应收计算准确
  - 提醒推送及时
  - 催收记录完整
  - 多维度视图（按客户/销售/时间）正常
  - 回款计划与实际对比准确
- Failure Signals: 
  - 应收金额与手工台账偏差>1%
  - 提醒推送延迟>5分钟
  - 催收记录字段缺失
  - 视图筛选结果错误
- Evidence Shape: 
  - 测试报告覆盖所有AC
  - 应收总览页面截图
  - 回款报表截图
  - 提醒推送日志

## User Story (expanded)
- Source: `spec/requirements/user_stories_fin.md`
- NOTE: expanded = full verbatim blocks (no summary); Source-only is FAIL.
- Snapshot (full blocks, keep original order; one block per US):

---
```
---
id: US-FIN-001
sn: FIN
---

## US-FIN-001: 应收应付全景视图

**业务背景**：
财务需要掌握全公司现金流状况，但数据分散在不同系统，汇总困难且容易遗漏。

**As a** 财务人员  
**I want** 查看全公司应收应付账款和回款计划  
**So that** 准确掌握现金流状况

**INVEST 六维度评估**：
- **Independent（独立）**: 数据聚合展示功能
- **Negotiable（可协商）**: 展示维度和报表格式可调整
- **Valuable（有价值）**: 全局掌握财务状况
- **Estimable（可估算）**: 规模 M，2周左右
- **Small（小）**: 数据聚合和展示
- **Testable（可测试）**: 通过 AC-FIN-001~002 验证

**规模**: M  
**依赖**: US-QUOT-002（需报价/订单数据）  
**相关 AC**: AC-FIN-001, AC-FIN-002
```

---
```
---
id: US-FIN-002
sn: FIN
---

## US-FIN-002: 智能回款催收

**业务背景**：
回款催收依赖财务手工跟进，销售配合度不高。缺乏系统提醒导致催收不及时，影响资金周转。

**As a** 销售代表  
**I want** 系统提醒即将到期和已逾期的应收账款  
**So that** 及时催收，保障回款

**INVEST 六维度评估**：
- **Independent（独立）**: 催收提醒功能独立
- **Negotiable（可协商）**: 提醒时间和升级规则可配置
- **Valuable（有价值）**: 提升回款及时率
- **Estimable（可估算）**: 规模 M，1-2周
- **Small（小）**: 提醒和任务跟踪功能
- **Testable（可测试）**: 通过 AC-FIN-003~004 验证

**规模**: M  
**依赖**: US-FIN-001（需应收数据）  
**相关 AC**: AC-FIN-003, AC-FIN-004
```

## Acceptance Criteria (expanded)
- Source: `spec/requirements/acceptance_criteria_fin.md`
- NOTE: expanded = full verbatim AC list; Source-only is FAIL.
- Snapshot (full list, keep original numbering and grouping):

```
---
id: AC-FIN-001
sn: FIN
source_us: US-FIN-001
---

## AC-FIN-001: 应收账款多维视图

**Given** 财务人员已登录并有权限
**When** 进入应收全景页面
**Then** 系统支持按客户/按销售/按时间维度查看应收账款，显示：应收总额、已收金额、未收金额、逾期金额

---

## AC-FIN-002: 回款计划与实际对比

**Given** 本月有10笔预计回款计划
**When** 财务人员查看回款计划报表
**Then** 系统展示：计划回款金额 vs 实际回款金额、回款完成率、差异分析

---

## AC-FIN-003: 智能回款催收提醒

**Given** 某笔账款将在3天后到期
**When** 系统每日检查到期提醒规则
**Then** 推送提醒给负责销售："XX客户账款将于3天后到期，请跟进催收"

**And** 正常场景 - 逾期后升级:
**Given** 某笔账款已逾期7天
**When** 销售仍未标记催收进展
**Then** 系统自动升级提醒给销售主管，并标记为"需关注"

---

## AC-FIN-004: 催收任务跟踪

**Given** 销售收到催收提醒并联系客户
**When** 在系统中记录催收结果
**Then** 系统保存：催收时间、沟通方式、客户反馈、承诺回款日期、下次跟进提醒

**And** 异常场景 - 客户拒绝付款:
**Given** 客户表示暂时无力付款
**When** 销售记录催收结果选择"客户拒绝"
**Then** 系统要求填写原因，并自动升级风险等级，通知财务和主管
```

## Scenario Collection (expanded)
- Source: `spec/verification/VS-FIN-001/sc.md`
- NOTE: expanded = full verbatim scenarios; Source-only is FAIL.
- Snapshot (full block, keep original headings/format; paste verbatim):

```
---
id: SC-FIN-001
sn: FIN
slice_id: VS-FIN-001
primary_us: US-FIN-001
source_us:
  - US-FIN-001
  - US-FIN-002
---

# Scenario Collection - 财务应收场景

> **对应 GOAL**: [GOAL-FIN-001](./goal.md)  
> **主 US**: US-FIN-001

---

## Scenarios

### Scenario: 查看应收总览

**Given** 财务已登录  
**When** 进入应收管理页面  
**Then** 应显示应收总额、已收、未收、逾期金额  
**And** 支持按客户/销售/时间维度筛选

---

### Scenario: 回款提醒推送

**Given** 某账款将在3天后到期  
**When** 系统每日检查到期提醒规则  
**Then** 应推送提醒给负责销售  
**And** 显示账款金额和客户信息

---

### Scenario: 记录催收结果

**Given** 销售收到催收提醒并联系客户  
**When** 在系统中记录催收结果  
**Then** 应保存催收时间、方式、客户反馈  
**And** 可设置下次跟进提醒

---

## Coverage (AC/DoD → Scenario)

| AC/DoD 条目 | 覆盖场景 |
|-------------|----------|
| 应收应付全景 | 查看应收总览 |
| 回款提醒 | 回款提醒推送 |
| 催收跟踪 | 记录催收结果 |
```

## Runnable Demo Gate
- Run: 启动后端服务，访问财务应收页面，执行视图筛选和报表查询
- Observe: 
  - 应收总览数据正确（总额、已收、未收、逾期）
  - 多维度筛选功能正常
  - 回款计划对比报表准确
  - 提醒推送及时
  - 催收记录保存完整
- Evidence: 录屏或截图保存到 `exec_evidence.md`

## SSOT Backfill
- Backfill Facts: 
  - 应收计算公式需在Dashboard记录
  - 回款计划数据来源需在Dashboard记录
  - 提醒规则配置需在Dashboard记录
  - 催收升级联动逻辑需在Dashboard记录

## GOAL_COVERAGE + 注释指引
- primary_us: US-FIN-001
- source_us: US-FIN-001, US-FIN-002
- sc_ref: SC-FIN-001
- (optional) source_vs: VS-FIN-001
- (optional) upstream_us: US-QUOT-002

## Code Trace Guidance
- Use `GOAL/TRACE` Canonical Block from below; place in file header (top ~30 lines).
- Tie comments to `primary_us/source_us/sc_ref` and this slice `GOAL`.
- Before Round 1, run DRY guard; if `NO_DELTA`, do not change code (record-only).
- Traceability Contract below is SSOT; markers must be derived from it.

## Code Trace（Execution Phase｜执行期）
- Core files:
  - `backend/app/modules/finance/services/receivable_service.py`
  - `backend/app/modules/finance/services/collection_plan_service.py`
  - `backend/app/modules/finance/services/reminder_service.py`
  - `backend/app/modules/finance/services/collection_task_service.py`
  - `frontend/src/modules/finance/components/ReceivableDashboard.tsx`
  - `frontend/src/modules/finance/components/CollectionPlanReport.tsx`
  - `frontend/src/modules/finance/components/CollectionTaskList.tsx`
  - `tests/modules/finance/test_receivable.py`
  - `tests/modules/finance/test_reminder.py`
  - `tests/modules/finance/test_collection_task.py`

- Canonical Block (Single-goal):
```python
# GOAL/TRACE: GOAL-FIN-001 | VS-FIN-001
# primary_us: US-FIN-001
# source_us: US-FIN-001, US-FIN-002
# sc_ref: SC-FIN-001
# AC_COVERAGE: AC-FIN-001, AC-FIN-002, AC-FIN-003, AC-FIN-004
```

### Traceability Contract (Required)
- SUBPLAN_REF: `_exec_specs/_current/_subplans_slices/VS-FIN-001/exec_spec_sub_plan.md`
- US_LIST: US-FIN-001, US-FIN-002
- AC_LIST: AC-FIN-001, AC-FIN-002, AC-FIN-003, AC-FIN-004
- GOAL_ID: GOAL-FIN-001
- SC_REF: SC-FIN-001
- SLICE_ID: VS-FIN-001
- TARGET_FILES:
  - `backend/app/modules/finance/services/receivable_service.py`
  - `backend/app/modules/finance/services/collection_plan_service.py`
  - `backend/app/modules/finance/services/reminder_service.py`
  - `backend/app/modules/finance/services/collection_task_service.py`
  - `frontend/src/modules/finance/components/ReceivableDashboard.tsx`
  - `frontend/src/modules/finance/components/CollectionPlanReport.tsx`
  - `frontend/src/modules/finance/components/CollectionTaskList.tsx`
  - `tests/modules/finance/test_receivable.py`
  - `tests/modules/finance/test_reminder.py`
  - `tests/modules/finance/test_collection_task.py`

## Runtime Variables Binding（Execution Phase｜执行期）
> Keys must match AICTXT `Config Contract (Env Vars)` via Dashboard `EFFECTIVE_POLICY`
- Reference: Dashboard `EFFECTIVE_POLICY` (TBD)
- Policy Notes (from AICTXT, if any): 待补充
- Policy Actions Table（覆写 AICTXT 表中每个 key）:
  | AICTXT Key | Action | Rationale / Evidence Pointer |
  |------------|--------|------------------------------|
  | FIN_REMINDER_DAYS_BEFORE | 配置到期前提醒天数 | 默认3天 |
  | FIN_ESCALATION_DAYS | 配置升级提醒天数 | 默认7天升级给主管 |
  | FIN_PLAN_SOURCE | 配置回款计划来源 | 手动录入/auto_from_order |

## Code Size Gate（Execution Phase｜执行期）
- `>600` 评估：YES (包含应收计算+报表+提醒+催收，预计700-900行)
- `>800` 必须分拆：NO (模块内聚，不宜分拆)

## SubPlan 启动协议（Execution Phase｜执行期）⭐ SUBPLAN_START_PROTOCOL
- 未提交变更收尾提交（如可提交）：提交前次slice变更
- 既有实现 delta 自检（DRY 守卫）：检查现有finance模块实现，对比需求差异
- Dashboard Start 记录：创建Dashboard条目，关联GOAL-FIN-001

## Round 计划
- Round 1: 实现应收应付全景视图 (AC-FIN-001)
  - 后端：应收数据聚合服务
  - 前端：应收总览仪表盘
  - 测试：数据准确性测试
- Round 2: 实现回款计划与实际对比 (AC-FIN-002)
  - 后端：回款计划服务
  - 前端：回款报表组件
  - 测试：对比计算测试
- Round 3: 实现智能回款催收提醒 (AC-FIN-003)
  - 后端：定时提醒任务
  - 后端：提醒推送服务
  - 前端：提醒列表组件
  - 测试：提醒触发测试
- Round 4: 实现催收任务跟踪 (AC-FIN-004)
  - 后端：催收记录服务
  - 前端：催收任务列表
  - 测试：记录保存测试
  - 集成测试 & 收尾

## 交付工件 × Evidence（推荐，初始预期）
- 应收全景视图服务 → 代码 + 测试报告
- 回款计划报表 → 代码 + 报表截图
- 智能提醒服务 → 代码 + 推送日志
- 催收任务跟踪 → 代码 + 任务记录截图

## SubPlan 完结协议（Execution Phase｜执行期）⭐ SUBPLAN_COMPLETION_PROTOCOL
- DASHBOARD_UPDATE: 更新GOAL-FIN-001状态为已完成
- TESTS: 所有AC对应的测试用例通过
- EVIDENCE: 测试报告、页面截图、推送日志存入evidence文件
- TRACEABILITY: 确保所有核心文件包含GOAL/TRACE注释块
- NEXT: 可进入VS-RISK-001（风控预警）或其他相关slice
