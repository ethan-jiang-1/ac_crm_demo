# ExecSpecMasterPlan.md

## 项目元信息
- Project: intelligent_crm_mgmt
- Description: 面向软件集成商的 B2B CRM 系统
- Constraints: master/ExecSpecMasterConstraints.md

## SubPlan 索引（静态蓝图）
| WS | 文件 | 类型 | GOAL | Phase | 预估 Round | 依赖（WS清单/说明） |
|----|------|------|------|-------|------------|----------------------|
| WS00 | `_subplans_non_slice/ExecSpecSubPlan_00_INFRASTRUCTURE.md` | INFRASTRUCTURE | N/A | A | 3-4 | 无 (首个) |
| WS01 | `_subplans_slices/VS-AUTH-001/exec_spec_sub_plan.md` | GOAL-AUTH | GOAL-AUTH-001 | A | 4-5 | WS00 (INFRA) |
| WS02 | `_subplans_slices/VS-CUST-001/exec_spec_sub_plan.md` | GOAL-CUST | GOAL-CUST-001 | A | 4-5 | WS01 (AUTH) |
| WS03 | `_subplans_slices/VS-PROD-001/exec_spec_sub_plan.md` | GOAL-PROD | GOAL-PROD-001 | A | 4-5 | WS00 (INFRA) |
| WS04 | `_subplans_non_slice/ExecSpecSubPlan_10_INTEGRATION_PHASE1.md` | INTEGRATION_PHASE1 | N/A | A-B | 2-3 | WS02, WS03 (AUTH, CUST, PROD 基础可用) |
| WS05 | `_subplans_slices/VS-QUOT-001/exec_spec_sub_plan.md` | GOAL-QUOT | GOAL-QUOT-001 | B | 5-6 | WS03 (PROD) |
| WS06 | `_subplans_slices/VS-SALE-001/exec_spec_sub_plan.md` | GOAL-SALE | GOAL-SALE-001 | B | 5-6 | WS02, WS05 (CUST, QUOT) |
| WS07 | `_subplans_slices/VS-RISK-001/exec_spec_sub_plan.md` | GOAL-RISK | GOAL-RISK-001 | B | 4-5 | WS02, WS06 (CUST, SALE) |
| WS08 | `_subplans_slices/VS-FIN-001/exec_spec_sub_plan.md` | GOAL-FIN | GOAL-FIN-001 | B | 4-5 | WS05, WS06 (QUOT, SALE) |
| WS09 | `_subplans_slices/VS-REPT-001/exec_spec_sub_plan.md` | GOAL-REPT | GOAL-REPT-001 | C | 4-5 | WS06, WS07, WS08 (SALE, RISK, FIN) |
| WS10 | `_subplans_slices/VS-MOBILE-001/exec_spec_sub_plan.md` | GOAL-MOBILE | GOAL-MOBILE-001 | C | 4-5 | WS01 (AUTH) |
| WS11 | `_subplans_non_slice/ExecSpecSubPlan_11_INTEGRATION_FINAL.md` | INTEGRATION_FINAL | N/A | C | 3-4 | WS09, WS10 (全部 GOAL 完成) |

## Phase 依赖与集成节奏
- Phase Graph / value_path:
  ```
  Phase A (基础设施 + 核心域):
    INFRA → AUTH → CUST → PROD → [INTEGRATION_PHASE1]
  
  Phase B (业务域):
    PROD → QUOT → SALE → [RISK, FIN]
  
  Phase C (分析 + 移动端 + 验收):
    SALE → REPT
    AUTH → MOBILE
    [全部] → INTEGRATION_FINAL
  ```
- Integration Points: INTEGRATION_PHASE1 (after Phase A), INTEGRATION_FINAL (after Phase C)
- Buffers / Risk Plan:
  - 外部依赖风险: 微信OAuth、短信服务商 (标记在 AUTH SubPlan)
  - AI服务风险: Kimi API 可用性 (标记在 RISK, REPT SubPlan)
  - 数据一致性风险: 财务数据精确性 (标记在 FIN SubPlan)

## Integration Cadence（机械判定）
INTEGRATION_CADENCE_RECOMMENDATION: 3
INTEGRATION_CADENCE_SCORE_TOTAL: 7
INTEGRATION_CADENCE_SCORE_BREAKDOWN: boundary=2 interface=2 data=1 runtime=1 collab=1
INTEGRATION_CADENCE_TRIGGERS_HIT: API, SCHEMA, AUTH

INTEGRATION_POINTS_TABLE:
| N | after_subplan | covered_goals | reason_tags | runnable_demo_gate | tests_gate | evidence_target |
|---|--------------|--------------|------------|--------------------|-----------|----------------|
| 1 | `_subplans_slices/VS-PROD-001/exec_spec_sub_plan.md` | GOAL-AUTH-001, GOAL-CUST-001, GOAL-PROD-001 | API, SCHEMA, AUTH | 用户可登录 → 创建客户 → 查看产品目录 | pytest tests/auth, tests/customer, tests/product 通过 | Dashboard Progress Snapshot |
| FINAL | `_subplans_slices/VS-MOBILE-001/exec_spec_sub_plan.md` | ALL (9 GOALs) | API, SCHEMA, DATA, AUTH, UI | 完整销售流程: 登录 → 客户 → 报价 → 成交 → 报表 | 全量测试通过 + E2E场景通过 | Dashboard Progress Snapshot + Git commit |

## GOAL 覆盖矩阵（计划期望）
| id | sn | primary_us | sc_ref | assigned_subplan |
|----|----|------------|--------|------------------|
| GOAL-AUTH-001 | AUTH | US-AUTH-001 | SC-AUTH-001 | `_subplans_slices/VS-AUTH-001/` |
| GOAL-CUST-001 | CUST | US-CUST-001 | SC-CUST-001 | `_subplans_slices/VS-CUST-001/` |
| GOAL-PROD-001 | PROD | US-PROD-001 | SC-PROD-001 | `_subplans_slices/VS-PROD-001/` |
| GOAL-QUOT-001 | QUOT | US-QUOT-001 | SC-QUOT-001 | `_subplans_slices/VS-QUOT-001/` |
| GOAL-SALE-001 | SALE | US-SALE-001 | SC-SALE-001 | `_subplans_slices/VS-SALE-001/` |
| GOAL-RISK-001 | RISK | US-RISK-001 | SC-RISK-001 | `_subplans_slices/VS-RISK-001/` |
| GOAL-FIN-001 | FIN | US-FIN-001 | SC-FIN-001 | `_subplans_slices/VS-FIN-001/` |
| GOAL-REPT-001 | REPT | US-REPT-001 | SC-REPT-001 | `_subplans_slices/VS-REPT-001/` |
| GOAL-MOBILE-001 | MOBILE | US-MOBILE-001 | SC-MOBILE-001 | `_subplans_slices/VS-MOBILE-001/` |

## HITL / 风险 / KPI 约定
- HITL checkpoints:
  - 外部服务配置 (微信OAuth、短信服务) — 需要真实凭证
  - AI服务集成 (Kimi API) — 需要 API Key
  - 移动端测试 — 需要真机或模拟器环境
- Risk recovery:
  - 外部服务不可用: 使用 Mock 实现继续开发，标记 `📌 待集成`
  - AI服务不可用: 降级为规则引擎，标记 `📌 待AI化`
- KPI plan (static):
  - 单元测试覆盖率 ≥ 70%
  - API 契约测试 100% 通过
  - 关键路径 E2E 测试通过

## Dashboard 引用
- Dashboard: master/ExecSpecMasterDashboard.md
