# exec_spec_sub_plan.md

> SUBPLAN_KEY: SLICE:VS-RISK-001

## 元信息
- Summary: 实现风控预警系统 - 客户健康度评分、风险信号识别、应收账款账龄分析、AI预警功能
- Confidence Threshold: 75%
- SubPlan Type: SLICE
- Primary Goal: GOAL-RISK-001
- Slice ID: VS-RISK-001
- Estimated Rounds: 3-4

## 📚 必读文档
- `spec/verification/VS-RISK-001/goal.md` (GOAL-RISK-001)
- `spec/verification/VS-RISK-001/sc.md` (SC-RISK-001)
- `spec/requirements/user_stories_risk.md` (US-RISK-001, US-RISK-002)
- `spec/requirements/acceptance_criteria_risk.md` (AC-RISK-001~004)

## Goal（目标）
- What: 实现完整的风控预警系统，包括客户健康度评分模型、风险信号识别与分级预警、应收账款账龄分析、逾期账款催收升级功能
- Why: 客户经营状况变化难以及时掌握，缺乏预警机制导致坏账风险高；应收账款管理依赖人工台账，账龄不清、逾期跟进不及时
- Boundary / Out of Scope: 
  - In Scope: 客户健康度评分、风险预警推送、账龄分析报表、催收升级工作流
  - Out of Scope: 日常审批流程、成本核算、法务系统对接

## Strategy（手段）
- Strategy Summary: 采用"评分模型+规则引擎+定时任务"三层架构。先实现客户健康度评分（AC-RISK-001），再构建风险信号识别与预警推送（AC-RISK-002），最后实现账龄分析和催收升级（AC-RISK-003/004）
- Key Decisions / Constraints: 
  - AI评分模型采用规则加权法（V1），预留机器学习扩展接口
  - 预警级别：低/中/高三级，对应不同通知渠道
  - 账龄区间：30/60/90/180天标准分段
  - 催收升级节点：到期前3天→逾期7天→逾期30天→逾期90天
- Integration Points: 
  - 依赖客户数据（US-CUST-001）
  - 依赖财务应收数据（US-FIN-001）
  - 与通知系统集成（企业微信/邮件/短信）

### Shared Decisions Impact
- Impact: REQUESTED
- Decision Requests (if any):
  - AI评分模型V1采用规则加权还是集成ML模型
  - 预警通知渠道配置（是否需企业微信/短信接口）
  - 信用额度检查是否拦截订单创建
- Risks & Recovery Signals: 
  - 风险：客户数据不完整导致评分不准 → 恢复信号：增加数据质量校验
  - 风险：预警规则过于敏感导致骚扰 → 恢复信号：增加阈值调优机制

## Acceptance（验收）
- DoD (Pass): 
  - 单元测试覆盖率 ≥ 70%
  - 预警准确率 > 70%
  - 账龄计算准确
  - 催收提醒及时
  - 客户健康度0-100分评分正确
  - 风险分级（健康/关注/风险/高危）正确
- Failure Signals: 
  - 评分与手工计算偏差>10%
  - 预警漏报率>15%
  - 催收升级触发失败
  - 账龄区间金额汇总不平
- Evidence Shape: 
  - 测试报告覆盖所有AC
  - 预警推送日志
  - 账龄分析报表截图

## User Story (expanded)
- Source: `spec/requirements/user_stories_risk.md`
- NOTE: expanded = full verbatim blocks (no summary); Source-only is FAIL.
- Snapshot (full blocks, keep original order; one block per US):

---
```
---
id: US-RISK-001
sn: RISK
---

## US-RISK-001: 客户风险预警

**业务背景**：
客户经营状况变化难以及时掌握，往往出现付款问题时才发现风险。缺乏预警机制导致坏账风险高。

**As a** 销售主管/财务  
**I want** 接收AI预警（客户经营异常、付款延迟、项目交付风险）  
**So that** 提前干预，降低坏账和客诉风险

**INVEST 六维度评估**：
- **Independent（独立）**: 预警功能独立
- **Negotiable（可协商）**: 预警规则和阈值可配置
- **Valuable（有价值）**: 提前识别风险，减少损失
- **Estimable（可估算）**: 规模 L，需2-3周（含AI模型）
- **Small（小）**: 聚焦风险识别和预警推送
- **Testable（可测试）**: 通过 AC-RISK-001~002 验证

**规模**: L  
**依赖**: US-CUST-001, US-FIN-001（需客户和财务数据）  
**相关 AC**: AC-RISK-001, AC-RISK-002
```

---
```
---
id: US-RISK-002
sn: RISK
---

## US-RISK-002: 应收账款风险管控

**业务背景**：
应收账款管理依赖人工台账，账龄不清、逾期跟进不及时，导致回款周期长、坏账率高。

**As a** 财务人员  
**I want** 查看应收账款账龄分析和逾期预警  
**So that** 及时催收，降低回款风险

**INVEST 六维度评估**：
- **Independent（独立）**: 账龄分析基于已有数据
- **Negotiable（可协商）**: 账龄区间和预警规则可配置
- **Valuable（有价值）**: 清晰掌握应收状况，主动催收
- **Estimable（可估算）**: 规模 M，1-2周
- **Small（小）**: 账龄展示和预警功能
- **Testable（可测试）**: 通过 AC-RISK-003~004 验证

**规模**: M  
**依赖**: US-FIN-001（需应收数据）  
**相关 AC**: AC-RISK-003, AC-RISK-004
```

## Acceptance Criteria (expanded)
- Source: `spec/requirements/acceptance_criteria_risk.md`
- NOTE: expanded = full verbatim AC list; Source-only is FAIL.
- Snapshot (full list, keep original numbering and grouping):

```
---
id: AC-RISK-001
sn: RISK
source_us: US-RISK-001
---

## AC-RISK-001: 客户健康度评分模型

**Given** 系统已积累客户的多维度数据
**When** 系统每日计算客户健康度
**Then** 生成0-100分的健康度评分，并划分为：健康(80-100)、关注(60-79)、风险(40-59)、高危(0-39)

---

## AC-RISK-002: 风险信号识别与预警

**Given** 某客户出现风险信号（长时间未互动/付款逾期/投诉记录）
**When** 系统检测到信号并触发预警规则
**Then** 自动生成分级预警：低风险（系统消息）、中风险（+邮件）、高风险（+企业微信+短信）

**And** 正常场景 - 付款逾期预警:
**Given** 某客户应付账款已逾期15天
**When** 系统每日检查应收账款
**Then** 标记为"中风险"，推送预警给负责销售和财务，建议启动催收

**And** 正常场景 - 长时间未互动预警:
**Given** 某A级客户已45天无任何互动记录
**When** 系统每周检查客户活跃度
**Then** 标记为"关注"，提醒销售代表"重要客户可能流失，建议联系"

---

## AC-RISK-003: 应收账款账龄分析

**Given** 财务进入应收管理页面
**When** 查看账龄分析报表
**Then** 系统展示：30天内/30-60天/60-90天/90-180天/180天以上各区间应收账款金额和占比

---

## AC-RISK-004: 逾期账款催收升级

**Given** 某账款已逾期
**When** 根据逾期天数触发不同级别催收
**Then** 系统执行：到期前3天（提醒销售）、逾期7天（主管介入）、逾期30天（财务催收）、逾期90天（法务介入）

**And** 边界条件 - 客户信用额度:
**Given** 某客户信用额度为50万，当前已逾期30万
**When** 销售尝试创建新的50万订单
**Then** 系统拦截并提示"该客户信用额度不足，需先结清逾期款项"
```

## Scenario Collection (expanded)
- Source: `spec/verification/VS-RISK-001/sc.md`
- NOTE: expanded = full verbatim scenarios; Source-only is FAIL.
- Snapshot (full block, keep original headings/format; paste verbatim):

```
---
id: SC-RISK-001
sn: RISK
slice_id: VS-RISK-001
primary_us: US-RISK-001
source_us:
  - US-RISK-001
  - US-RISK-002
---

# Scenario Collection - 风控预警场景

> **对应 GOAL**: [GOAL-RISK-001](./goal.md)  
> **主 US**: US-RISK-001

---

## Scenarios

### Scenario: 客户风险预警触发

**Given** 某客户已逾期15天未付款  
**When** 系统每日运行风险检测  
**Then** 应生成"中风险"预警  
**And** 推送给负责销售和财务

---

### Scenario: 客户健康度评分

**Given** 客户有多维度行为数据  
**When** 系统计算健康度评分  
**Then** 应生成0-100分评分  
**And** 标记健康度等级（健康/关注/风险/高危）

---

### Scenario: 应收账龄分析

**Given** 财务查看应收管理页面  
**When** 选择账龄分析报表  
**Then** 应显示30/60/90/180天分布  
**And** 显示各区间金额和占比

---

### Scenario: 逾期催收升级

**Given** 某账款已逾期7天  
**When** 销售未标记催收进展  
**Then** 系统应升级给销售主管  
**And** 标记为"需关注"

---

## Coverage (AC/DoD → Scenario)

| AC/DoD 条目 | 覆盖场景 |
|-------------|----------|
| 客户风险预警 | 客户风险预警触发 |
| 客户健康度评分 | 客户健康度评分 |
| 应收账龄分析 | 应收账龄分析 |
| 逾期催收升级 | 逾期催收升级 |
```

## Runnable Demo Gate
- Run: 启动后端服务，访问风控预警仪表盘，执行账龄分析报表查询
- Observe: 
  - 客户健康度评分正确显示
  - 风险预警列表显示分级预警
  - 账龄分析图表数据准确
  - 催收升级流程触发正常
- Evidence: 录屏或截图保存到 `exec_evidence.md`

## SSOT Backfill
- Backfill Facts: 
  - 客户健康度评分算法需在Dashboard记录
  - 预警规则配置参数需在Dashboard记录
  - 账龄区间定义需在Dashboard记录
  - 催收升级时间节点需在Dashboard记录

## GOAL_COVERAGE + 注释指引
- primary_us: US-RISK-001
- source_us: US-RISK-001, US-RISK-002
- sc_ref: SC-RISK-001
- (optional) source_vs: VS-RISK-001
- (optional) upstream_us: US-CUST-001, US-FIN-001

## Code Trace Guidance
- Use `GOAL/TRACE` Canonical Block from below; place in file header (top ~30 lines).
- Tie comments to `primary_us/source_us/sc_ref` and this slice `GOAL`.
- Before Round 1, run DRY guard; if `NO_DELTA`, do not change code (record-only).
- Traceability Contract below is SSOT; markers must be derived from it.

## Code Trace（Execution Phase｜执行期）
- Core files:
  - `backend/app/modules/risk/services/health_score_service.py`
  - `backend/app/modules/risk/services/alert_service.py`
  - `backend/app/modules/finance/services/aging_service.py`
  - `backend/app/modules/risk/services/collection_service.py`
  - `frontend/src/modules/risk/components/RiskDashboard.tsx`
  - `frontend/src/modules/risk/components/HealthScoreCard.tsx`
  - `frontend/src/modules/finance/components/AgingAnalysisChart.tsx`
  - `tests/modules/risk/test_health_score.py`
  - `tests/modules/risk/test_alert_service.py`
  - `tests/modules/finance/test_aging_analysis.py`

- Canonical Block (Single-goal):
```python
# GOAL/TRACE: GOAL-RISK-001 | VS-RISK-001
# primary_us: US-RISK-001
# source_us: US-RISK-001, US-RISK-002
# sc_ref: SC-RISK-001
# AC_COVERAGE: AC-RISK-001, AC-RISK-002, AC-RISK-003, AC-RISK-004
```

### Traceability Contract (Required)
- SUBPLAN_REF: `_exec_specs/_current/_subplans_slices/VS-RISK-001/exec_spec_sub_plan.md`
- US_LIST: US-RISK-001, US-RISK-002
- AC_LIST: AC-RISK-001, AC-RISK-002, AC-RISK-003, AC-RISK-004
- GOAL_ID: GOAL-RISK-001
- SC_REF: SC-RISK-001
- SLICE_ID: VS-RISK-001
- TARGET_FILES:
  - `backend/app/modules/risk/services/health_score_service.py`
  - `backend/app/modules/risk/services/alert_service.py`
  - `backend/app/modules/finance/services/aging_service.py`
  - `backend/app/modules/risk/services/collection_service.py`
  - `frontend/src/modules/risk/components/RiskDashboard.tsx`
  - `frontend/src/modules/risk/components/HealthScoreCard.tsx`
  - `frontend/src/modules/finance/components/AgingAnalysisChart.tsx`
  - `tests/modules/risk/test_health_score.py`
  - `tests/modules/risk/test_alert_service.py`
  - `tests/modules/finance/test_aging_analysis.py`

## Runtime Variables Binding（Execution Phase｜执行期）
> Keys must match AICTXT `Config Contract (Env Vars)` via Dashboard `EFFECTIVE_POLICY`
- Reference: Dashboard `EFFECTIVE_POLICY` (TBD)
- Policy Notes (from AICTXT, if any): 待补充
- Policy Actions Table（覆写 AICTXT 表中每个 key）:
  | AICTXT Key | Action | Rationale / Evidence Pointer |
  |------------|--------|------------------------------|
  | RISK_ALERT_CHANNELS | 配置预警通知渠道 | 支持邮件/企业微信/短信 |
  | RISK_SCORE_THRESHOLD | 配置健康度分级阈值 | 健康80/关注60/风险40/高危0 |
  | AGING_BUCKETS | 配置账龄区间 | 30/60/90/180天 |
  | COLLECTION_ESCALATION_DAYS | 配置催收升级天数 | 3/7/30/90天 |

## Code Size Gate（Execution Phase｜执行期）
- `>600` 评估：YES (包含评分模型+预警引擎+账龄分析+催收升级，预计800-1000行)
- `>800` 必须分拆：NO (模块内聚，不宜分拆)

## SubPlan 启动协议（Execution Phase｜执行期）⭐ SUBPLAN_START_PROTOCOL
- 未提交变更收尾提交（如可提交）：提交前次slice变更
- 既有实现 delta 自检（DRY 守卫）：检查现有risk模块实现，对比需求差异
- Dashboard Start 记录：创建Dashboard条目，关联GOAL-RISK-001

## Round 计划
- Round 1: 实现客户健康度评分模型 (AC-RISK-001)
  - 后端：评分算法实现
  - 前端：健康度卡片组件
  - 测试：评分计算单元测试
- Round 2: 实现风险信号识别与预警 (AC-RISK-002)
  - 后端：预警规则引擎
  - 后端：通知推送服务
  - 前端：风险预警列表
  - 测试：预警触发测试
- Round 3: 实现应收账款账龄分析 (AC-RISK-003)
  - 后端：账龄计算服务
  - 前端：账龄分析图表
  - 测试：账龄汇总验证
- Round 4: 实现逾期账款催收升级 (AC-RISK-004)
  - 后端：催收工作流
  - 前端：催收任务列表
  - 测试：升级流程测试
  - 集成测试 & 收尾

## 交付工件 × Evidence（推荐，初始预期）
- 客户健康度评分服务 → 代码 + 测试报告
- 风险预警引擎 → 代码 + 预警推送日志
- 账龄分析报表 → 代码 + 报表截图
- 催收升级工作流 → 代码 + 工作流测试

## SubPlan 完结协议（Execution Phase｜执行期）⭐ SUBPLAN_COMPLETION_PROTOCOL
- DASHBOARD_UPDATE: 更新GOAL-RISK-001状态为已完成
- TESTS: 所有AC对应的测试用例通过
- EVIDENCE: 测试报告、预警日志、报表截图存入evidence文件
- TRACEABILITY: 确保所有核心文件包含GOAL/TRACE注释块
- NEXT: 可进入VS-FIN-001（财务应收）或其他相关slice
