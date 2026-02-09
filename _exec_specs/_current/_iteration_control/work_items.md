# work_items (Iteration Control SSOT)

## Current Board (SSOT)
| slice_id | Status | Now | Next | Evidence | Blocker | Exec Dashboard Ref |
|---|---|---|---|---|---|---|
| WS00_INFRA | completed | - | - | Git: 57b81c5, 5897441 | N/A | PS |
| WS01_AUTH | completed | - | - | Git: ca2de29→fa55a4b; 20/20 tests | N/A | PS |
| WS02_CUST | completed ✅ | - | - | Git: 9297f08; Tests: backend 209/209; Evidence: `_exec_specs/_current/_reports/WS04_backend_tests_2026-02-08.md` | N/A | PS |
| WS03_PROD | completed ✅ | - | - | Git: 9297f08; Tests: backend 209/209; Evidence: `_exec_specs/_current/_reports/WS04_backend_tests_2026-02-08.md` | N/A | PS |
| WS04_QUOT | completed ✅ | - | WS05_SALE | Tests: pricing_engine + quote_utils; Evidence: `_exec_specs/_current/_reports/WS04_QUOT_evidence.md` | N/A | PS |
| WS05_SALE | completed ✅ | Round 1-6 完成 | WS08_REPT | Git: 5f2d10c (R1-5), a89c014 (R6 tests) | N/A | PS |
| WS06_RISK | completed (tech debt) | 前端已补 | 补前端测试 | Git: 0ceb9a5 | N/A | PS |
| WS07_FIN | completed (tech debt) | 前端已补 | 补前端测试 | Git: 0ceb9a5 | N/A | PS |
| WS08_REPT | completed ✅ | Round 1-3 完成 | WS09_MOBILE | Git: c5d2830, 61f9b4b, d77abbf | N/A | PS |
| WS09_MOBILE | completed ✅ | Round 1-3 完成 | WS10_INTEGRATION_FINAL | Git: 8999609 | N/A | PS |
| WS10_INTEG1 | completed ✅ | 集成测试完成 | Handoff + coverage uplift | Report: `_exec_specs/_current/_reports/WS10_INTEGRATION_PHASE1_evidence_2026-02-09.md` | N/A | PS |
| WS11_INTEG_F | completed ✅ | Round 1-4 完成 | Handoff | Report: `_exec_specs/_current/_reports/WS11_INTEGRATION_FINAL_evidence_2026-02-08.md` | Coverage 71% (≥70) | PS |

## Snapshots (append-only; short)
- 2026-02-08: 状态同步 — 发现 WS04-WS08 代码已实现但追踪未更新, 补录实际进度
- 2026-02-08: WS06_RISK 前端 RiskDashboard 补齐 (Git: 0ceb9a5)
- 2026-02-08: WS07_FIN 前端 FinanceDashboard 补齐 (Git: 0ceb9a5)
- 2026-02-08: WS04_QUOT 前端详情Drawer+新建Modal 补齐 (Git: d5a53a3)
- 2026-02-08: WS05_SALE 订单详情Drawer 补齐 (Git: d5a53a3)
- 2026-02-08: WS08_REPT 分析仪表盘增强 — 客户分布+产品表现+错误处理
- 2026-02-08: WS04_QUOT R2 PricingEngine 实现 (4种计费模型+阶梯定价+折扣) + R6 Tests 13/13 passed 97% cov
- 2026-02-08: DRY Guard WS04_QUOT — Delta: Keep=后端PDF/分享/版本API已存在 | Add=前端PDF下载/分享链接/版本对比UI + 公共分享页 + quoteApi扩展 | Remove=NONE
- 2026-02-08: WS04_QUOT — 修复版本创建链路(quote_number后缀+parent_quote_id) + 过期分享访问记录 + QuoteService 持久化提交
- 2026-02-08: WS04_QUOT — PDF 头部补公司抬头/Logo占位 + 生成耗时告警日志
- 2026-02-08: WS04_QUOT 完结 — Tests 17 passed; PDF sample + evidence report
- 2026-02-08: WS02/WS03 async 测试基础设施修复完成；backend tests 209/209 passed
- 2026-02-08: [START] VS-SALE-001 — DRY Guard 完成，确认 NEW_IMPLEMENTATION
- 2026-02-08: WS05_SALE Round 1-5 完成 — 商机/漏斗/预测/提醒实现 + 前端页面 + 单元测试 (Git: 5f2d10c)
- 2026-02-08: WS05_SALE 完结 — API tests + 覆盖率证据补齐 (Git: a89c014; Report: `_exec_specs/_current/_reports/WS05_SALE_test_evidence_2026-02-08.md`)
- 2026-02-08: WS08_REPT 完结 — AI 洞察 + 排行榜 + 雷达图 + tests (Git: d77abbf; Report: `_exec_specs/_current/_reports/WS08_REPT_test_evidence_2026-02-08.md`)
- 2026-02-08: [START] VS-MOBILE-001 — DRY Guard 完成，确认 NEW_IMPLEMENTATION (PWA/外勤功能)
- 2026-02-08: WS09_MOBILE 完结 — 移动外勤功能 + tests (Git: 8999609; Report: `_exec_specs/_current/_reports/WS09_MOBILE_test_evidence_2026-02-08.md`)
- 2026-02-08: [START] WS11_INTEGRATION_FINAL — DRY Guard Delta: Keep=existing unit/api/integration tests | Add=backend e2e + frontend Playwright harness + full regression run
- 2026-02-08: WS11_INTEGRATION_FINAL 完结 — Full regression + E2E (Report: `_exec_specs/_current/_reports/WS11_INTEGRATION_FINAL_evidence_2026-02-08.md`); Coverage 65% (<70) tracked as tech debt
- 2026-02-09: WS10_INTEG1 完结 — 集成测试 + API契约校验 (Report: `_exec_specs/_current/_reports/WS10_INTEGRATION_PHASE1_evidence_2026-02-09.md`)
- 2026-02-09: Backend 全量回归重跑 — 229/229 passed; Coverage 65%
- 2026-02-09: Coverage uplift 完成 — 237/237 passed; Coverage 71% (≥70)
