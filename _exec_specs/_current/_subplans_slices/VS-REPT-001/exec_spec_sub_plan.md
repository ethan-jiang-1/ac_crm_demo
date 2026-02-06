# exec_spec_sub_plan.md

> SUBPLAN_KEY: SLICE:VS-REPT-001

## 元信息
- Summary: 实现报表分析系统，包含高管经营仪表盘、AI业务洞察、销售团队业绩分析
- Confidence Threshold: 85%
- SubPlan Type: SLICE
- Primary Goal: GOAL-REPT-001
- Slice ID: VS-REPT-001
- Estimated Rounds: 3-4

## 📚 必读文档
- `spec/verification/VS-REPT-001/goal.md`
- `spec/verification/VS-REPT-001/sc.md`
- `spec/requirements/user_stories_rept.md` (US-REPT-001, US-REPT-002)
- `spec/requirements/acceptance_criteria_rept.md` (AC-REPT-001~005)

## Goal（目标）
- What: 实现完整的报表分析系统，包括高管经营仪表盘（核心KPI展示）、AI业务洞察与预警、销售团队业绩分析、销售能力雷达图
- Why: 高管需要统一数据视图支持战略决策，销售总监需要系统化的业绩分析工具来识别优秀销售和培训需求
- Boundary / Out of Scope: 
  - 范围外：原始数据导出功能
  - 范围外：自定义报表配置（后续迭代）
  - 范围外：实时数据推送（使用定时刷新）

## Strategy（手段）
- Strategy Summary: 采用"数据聚合层 + 可视化组件"的分层架构。后端构建数据仓库聚合查询和KPI计算引擎，集成AI洞察生成；前端使用图表库实现仪表盘和雷达图，确保移动端适配
- Key Decisions / Constraints:
  - 数据聚合查询使用PostgreSQL物化视图优化性能
  - AI洞察基于规则引擎 + 简单统计模型（非LLM，控制成本）
  - 移动端优先采用响应式布局而非独立APP
  - 图表库选择 Apache ECharts（功能丰富、支持雷达图）
- Integration Points:
  - 依赖 US-SALE-002, US-FIN-001 的销售和财务数据
  - 与认证系统 US-AUTH-001 集成获取用户权限
### Shared Decisions Impact
- Impact: NONE
- Decision Requests (if any):
  - 无
- Risks & Recovery Signals:
  - 风险：KPI计算性能慢（>3s）→ 信号：添加物化视图缓存
  - 风险：AI洞察准确性低 → 信号：调整阈值算法或降级为纯统计

## Acceptance（验收）
- DoD (Pass):
  - 高管仪表盘显示4项核心KPI（签约额、回款额、毛利、新增客户数）
  - AI洞察区域显示异常波动、业务机会、风险预警
  - 业绩排行榜展示个人签约额/回款额排名、团队对比
  - 雷达图展示拓客/转化/客单价/回款四维能力
  - 移动端适配正常，核心KPI一屏可见
  - 单元测试覆盖率 ≥ 70%
- Failure Signals:
  - KPI数据与财务系统不一致
  - AI洞察误报率 > 30%
  - 移动端图表无法缩放或显示错位
- Evidence Shape: 运行测试套件，查看仪表盘截图，验证移动端响应式布局

## User Story (expanded)
- Source: `spec/requirements/user_stories_rept.md` (US-REPT-001, US-REPT-002)
- NOTE: expanded = full verbatim blocks (no summary); Source-only is FAIL.
- Snapshot (full blocks, keep original order; one block per US):

---
id: US-REPT-001
sn: REPT
---

## US-REPT-001: 高管经营仪表盘

**业务背景**：
高管需要及时了解公司经营状况，但缺乏统一的数据视图，信息获取滞后且碎片化。

**As a** 公司高管  
**I want** 查看业务核心指标和AI洞察  
**So that** 了解公司经营健康度，支持战略决策

**INVEST 六维度评估**：
- **Independent（独立）**: 仪表盘基于已有数据
- **Negotiable（可协商）**: KPI指标和展示方式可定制
- **Valuable（有价值）**: 高管决策的数据支撑
- **Estimable（可估算）**: 规模 L，需2-3周
- **Small（小）**: 核心KPI展示和AI洞察
- **Testable（可测试）**: 通过 AC-REPT-001~003 验证

**规模**: L  
**依赖**: US-SALE-002, US-FIN-001（需销售和财务数据）  
**相关 AC**: AC-REPT-001, AC-REPT-002, AC-REPT-003

---

---
id: US-REPT-002
sn: REPT
---

## US-REPT-002: 销售团队业绩分析

**业务背景**：
销售总监需要了解团队表现，识别优秀销售，发现培训需求，但缺乏系统化的业绩分析工具。

**As a** 销售总监  
**I want** 分析各区域/团队/个人的业绩和能力画像  
**So that** 识别明星销售，优化团队配置

**INVEST 六维度评估**：
- **Independent（独立）**: 业绩分析基于已有数据
- **Negotiable（可协商）**: 分析维度和评分模型可调整
- **Valuable（有价值）**: 科学评估销售能力，优化管理
- **Estimable（可估算）**: 规模 M，2周左右
- **Small（小）**: 业绩排名和能力画像
- **Testable（可测试）**: 通过 AC-REPT-004~005 验证

**规模**: M  
**依赖**: US-SALE-001（需销售数据）  
**相关 AC**: AC-REPT-004, AC-REPT-005

---

*文档: user_stories_rept.md | US数量: 2 | 最后更新: 2026-02-05 18:35:00*

## Acceptance Criteria (expanded)
- Source: `spec/requirements/acceptance_criteria_rept.md` (AC-REPT-001~005)
- NOTE: expanded = full verbatim AC list; Source-only is FAIL.
- Snapshot (full list, keep original numbering and grouping):

---
id: AC-REPT-001
sn: REPT
source_us: US-REPT-001
---

## AC-REPT-001: 高管经营仪表盘核心指标

**Given** 公司高管已登录系统
**When** 进入高管仪表盘
**Then** 系统展示核心KPI：本月签约额、本月回款额、本月毛利、新增客户数，及同比/环比变化

---

## AC-REPT-002: AI业务洞察

**Given** 系统已积累足够业务数据
**When** 高管查看AI洞察区域
**Then** 系统主动提示：异常波动（如某区域业绩突然下滑）、业务机会（如某产品需求上升）、风险预警（如大客户流失风险）

---

## AC-REPT-003: 移动端仪表盘适配

**Given** 高管使用手机打开系统
**When** 查看仪表盘
**Then** 系统自动适配手机屏幕，核心KPI一屏可见，图表可手势缩放，关键数据可点击查看详情

---

## AC-REPT-004: 销售团队业绩分析

**Given** 销售总监进入团队分析页面
**When** 查看业绩排行榜
**Then** 系统展示：个人签约额排名、个人回款额排名、团队对比、同比进步榜

---

## AC-REPT-005: 销售能力雷达图

**Given** 销售总监查看某销售代表详情
**When** 进入能力分析页
**Then** 系统展示该销售在四个维度的评分：拓客能力、转化率、客单价、回款率，形成雷达图直观展示优劣势

## Scenario Collection (expanded)
- Source: `spec/verification/VS-REPT-001/sc.md`
- NOTE: expanded = full verbatim scenarios; Source-only is FAIL.
- Snapshot (full block, keep original headings/format; paste verbatim):

---
id: SC-REPT-001
sn: REPT
slice_id: VS-REPT-001
primary_us: US-REPT-001
source_us:
  - US-REPT-001
  - US-REPT-002
---

# Scenario Collection - 报表分析场景

> **对应 GOAL**: [GOAL-REPT-001](./goal.md)  
> **主 US**: US-REPT-001

---

## Scenarios

### Scenario: 高管查看经营仪表盘

**Given** 高管已登录  
**When** 进入仪表盘页面  
**Then** 应显示本月签约额、回款额、毛利、新增客户数  
**And** 显示同比环比变化

---

### Scenario: AI业务洞察预警

**Given** 系统检测到业绩异常波动  
**When** 高管查看AI洞察区域  
**Then** 应显示异常预警提示  
**And** 给出可能原因分析

---

### Scenario: 销售业绩排名

**Given** 销售总监进入业绩分析页面  
**When** 查看本月业绩排名  
**Then** 应显示个人签约额排名  
**And** 显示团队对比数据

---

### Scenario: 销售能力雷达图

**Given** 销售总监查看某销售详情  
**When** 进入能力分析页  
**Then** 应显示拓客/转化/客单价/回款四维雷达图

---

## Coverage (AC/DoD → Scenario)

| AC/DoD 条目 | 覆盖场景 |
|-------------|----------|
| 高管仪表盘 | 高管查看经营仪表盘 |
| AI业务洞察 | AI业务洞察预警 |
| 业绩分析 | 销售业绩排名 |
| 能力雷达图 | 销售能力雷达图 |

---

*最后更新: 2026-02-05*

## Runnable Demo Gate
- Run: 访问 `/dashboard` 和 `/reports/performance` 页面
- Observe: 
  - 仪表盘显示4项KPI卡片，带同比/环比箭头
  - AI洞察区域显示智能提示
  - 业绩排行榜支持排序和筛选
  - 雷达图正确渲染四维数据
- Evidence: 保存页面截图，验证移动端浏览器显示效果

## SSOT Backfill
- Backfill Facts:
  - 确认数据源表结构（sales_orders, financial_records, customers）
  - KPI计算口径与财务部门确认一致
  - 雷达图四个维度权重公式确定

## GOAL_COVERAGE + 注释指引
- primary_us: US-REPT-001
- source_us: US-REPT-001, US-REPT-002
- sc_ref: SC-REPT-001
- (optional) source_vs: VS-REPT-001
- (optional) upstream_us: US-SALE-001, US-SALE-002, US-FIN-001

## Code Trace Guidance
- Use `GOAL/TRACE` Canonical Block from below; place in file header (top ~30 lines).
- Tie comments to `primary_us/source_us/sc_ref` and this slice `GOAL`.
- Before Round 1, run DRY guard; if `NO_DELTA`, do not change code (record-only).
- Traceability Contract below is SSOT; markers must be derived from it.

## Code Trace（Execution Phase｜执行期）
- Core files:
  - `backend/app/services/report_service.py`
  - `backend/app/api/v1/endpoints/reports.py`
  - `frontend/src/pages/Dashboard/ExecutiveDashboard.tsx`
  - `frontend/src/pages/Reports/PerformanceAnalysis.tsx`
  - `frontend/src/components/Charts/RadarChart.tsx`

- Canonical Block (Single-goal):
  ```python
  # GOAL/TRACE: GOAL-REPT-001 | VS-REPT-001
  # primary_us: US-REPT-001 | source_us: US-REPT-001, US-REPT-002
  # sc_ref: SC-REPT-001
  # Impl: 报表分析系统 - 仪表盘与业绩分析
  ```

### Traceability Contract (Required)
- SUBPLAN_REF: `_exec_specs/_current/_subplans_slices/VS-REPT-001/exec_spec_sub_plan.md`
- US_LIST: US-REPT-001, US-REPT-002
- AC_LIST: AC-REPT-001, AC-REPT-002, AC-REPT-003, AC-REPT-004, AC-REPT-005
- GOAL_ID: GOAL-REPT-001
- SC_REF: SC-REPT-001
- SLICE_ID: VS-REPT-001
- TARGET_FILES:
  - `backend/app/services/report_service.py`
  - `backend/app/services/ai_insight_service.py`
  - `backend/app/api/v1/endpoints/reports.py`
  - `frontend/src/pages/Dashboard/ExecutiveDashboard.tsx`
  - `frontend/src/pages/Reports/PerformanceAnalysis.tsx`
  - `frontend/src/components/Charts/RadarChart.tsx`
  - `frontend/src/components/Charts/KPICard.tsx`
  - `tests/backend/test_report_service.py`
  - `tests/frontend/ReportDashboard.test.tsx`

## Runtime Variables Binding（Execution Phase｜执行期）
> Keys must match AICTXT `Config Contract (Env Vars)` via Dashboard `EFFECTIVE_POLICY`（若 AICTXT 写 `NO_DEDICATED_PORTS`，在此说明"复用系统端口/外部配置"，不要自造变量）
- Reference: 系统统一端口配置（8000后端 / 3000前端）
- Policy Notes (from AICTXT, if any): 复用现有服务端口，无独立端口需求
- Policy Actions Table（覆写 AICTXT 表中每个 key，包括 `NO_DEDICATED_PORTS` Sentinel）:
  | AICTXT Key | Action | Rationale / Evidence Pointer |
  |------------|--------|------------------------------|
  | NO_DEDICATED_PORTS | 复用系统端口 | 报表服务作为功能模块集成到现有服务中 |
  | KPI_CACHE_TTL | 配置300秒缓存 | 仪表盘数据允许5分钟延迟，减轻DB压力 |

## Code Size Gate（Execution Phase｜执行期）
- `>600` 评估：YES（仪表盘+业绩分析+雷达图，预估800-1000行）
- `>800` 必须分拆：NO（按模块分文件，单文件控制在500行内）

## SubPlan 启动协议（Execution Phase｜执行期）⭐ SUBPLAN_START_PROTOCOL
- 未提交变更收尾提交（如可提交）：确保前端依赖echarts已安装
- 既有实现 delta 自检（DRY 守卫）：检查是否已有report相关代码；列出保留/新增/移除差值；若无差值写 NO_DELTA + 证据
- Dashboard Start 记录：创建work_item记录GOAL-REPT-001启动状态

## Round 计划
- Round 1: 后端KPI计算服务 + 数据聚合查询API
- Round 2: 前端高管仪表盘页面 + KPI卡片组件
- Round 3: 业绩分析页面 + 雷达图组件 + AI洞察区域
- Round 4: 移动端适配优化 + 测试覆盖 + 验收

## 交付工件 × Evidence（推荐，初始预期）
- 后端API接口 → Postman测试集合 + API文档
- 仪表盘页面截图 → 保存在 `_exec_specs/_current/_evidence/VS-REPT-001/`
- 雷达图渲染截图 → 同上
- 测试覆盖率报告 → pytest-cov / jest coverage
- 移动端适配截图 → 手机浏览器测试截图

## SubPlan 完结协议（Execution Phase｜执行期）⭐ SUBPLAN_COMPLETION_PROTOCOL
- DASHBOARD_UPDATE: 更新work_item状态为completed，记录实际耗时
- TESTS: 单元测试覆盖率 ≥ 70%，集成测试通过所有AC场景
- EVIDENCE: 仪表盘截图、雷达图截图、测试报告保存到evidence目录
- TRACEABILITY: 代码文件头部添加GOAL/TRACE注释，关联US/AC/SC
- NEXT: 准备进入VS-REPT-001验收，或转入下一个Slice开发
