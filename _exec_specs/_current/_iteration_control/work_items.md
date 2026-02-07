# work_items (Iteration Control SSOT)

## Current Board (SSOT)
| slice_id | Status | Now | Next | Evidence | Blocker | Exec Dashboard Ref |
|---|---|---|---|---|---|---|
| WS00_INFRA | completed | - | - | Git: 57b81c5, 5897441 | N/A | PS |
| WS01_AUTH | completed | - | - | Git: ca2de29→fa55a4b; 20/20 tests | N/A | PS |
| WS02_CUST | completed (tech debt) | - | 修复 async 测试 | Git: f57fb8d→d64683b; 5/10 tests | async test infra | PS |
| WS03_PROD | completed (tech debt) | - | 修复 async 测试 | Git: 6089c79, c66e0f0; 6/17 tests | async test infra | PS |
| WS04_QUOT | in_progress (45%) | 后端完整 | 补前端创建/详情页+测试 | Git: 593f642, 826f8d6 | N/A | PS |
| WS05_SALE | in_progress (35%) | 订单+漏斗分析 | 评估 Opportunity 模型需求 | Git: 944c0f0, 02d98c3 | N/A | PS |
| WS06_RISK | in_progress (65%) | 后端完整 | 补前端风控仪表盘 | 模型+API+服务+测试 | N/A | PS |
| WS07_FIN | in_progress (70%) | 后端完整 | 补前端应收/催收页面 | 模型+API+服务+测试 | N/A | PS |
| WS08_REPT | in_progress (50%) | 基础分析 | 补 AI 洞察+高管仪表盘 | Git: c5d2830, 61f9b4b | N/A | PS |
| WS09_MOBILE | pending | - | 待启动 | - | WS01 | PS |
| WS10_INTEG1 | skipped | - | 补做或合并到 FINAL | Phase A 完成但未验证 | N/A | PS |
| WS11_INTEG_F | pending | - | 待全部完成 | - | ALL | PS |

## Snapshots (append-only; short)
- 2026-02-08: 状态同步 — 发现 WS04-WS08 代码已实现但追踪未更新, 补录实际进度
