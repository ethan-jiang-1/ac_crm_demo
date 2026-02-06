# 核心用户故事索引 (User Stories Index)

> **入口类型**: MIXED

---

## Story Namespace 注册

| SN | 业务域 | 覆盖范围 | 排除范围 |
|----|--------|---------|---------|
| **AUTH** | 认证授权 | 登录、权限、角色管理 | 具体业务功能 |
| **CUST** | 客户管理 | 客户档案、跟进记录、分级标签 | 合同/订单/财务 |
| **PROD** | 产品目录 | 多品类软件管理、版本、基础定价 | 客户专属报价 |
| **QUOT** | 报价收费 | 复杂收费模型配置、报价单生成 | 财务结算/开票 |
| **SALE** | 销售流程 | 商机、漏斗、预测、团队协作 | 交付实施 |
| **RISK** | 风控预警 | 客户风险、回款风险、AI预警 | 日常审批 |
| **FIN** | 财务应收 | 应收应付、回款跟踪、账龄分析 | 成本核算/税务 |
| **REPT** | 报表分析 | 业绩报表、AI洞察、高管视图 | 原始数据导出 |
| **MOBILE** | 移动端专项 | 外勤、签到、语音录入等移动场景 | - |

---

## 用户故事文档列表

| 文档 | 业务域 | US数量 | 需求文档 | 设计文档 | 验证文档 |
|------|--------|--------|----------|----------|----------|
| 🔐 **认证授权** | AUTH | 1 | [US](./user_stories_auth.md) | [VS](../design/vertical_slice_auth.md) | [GOAL](../verification/VS-AUTH-001/goal.md) |
| 👥 **客户管理** | CUST | 2 | [US](./user_stories_cust.md) | [VS](../design/vertical_slice_cust.md) | [GOAL](../verification/VS-CUST-001/goal.md) |
| 📦 **产品目录** | PROD | 1 | [US](./user_stories_prod.md) | [VS](../design/vertical_slice_prod.md) | [GOAL](../verification/VS-PROD-001/goal.md) |
| 💰 **报价收费** | QUOT | 2 | [US](./user_stories_quot.md) | [VS](../design/vertical_slice_quot.md) | [GOAL](../verification/VS-QUOT-001/goal.md) |
| 📈 **销售流程** | SALE | 3 | [US](./user_stories_sale.md) | [VS](../design/vertical_slice_sale.md) | [GOAL](../verification/VS-SALE-001/goal.md) |
| ⚠️ **风控预警** | RISK | 2 | [US](./user_stories_risk.md) | [VS](../design/vertical_slice_risk.md) | [GOAL](../verification/VS-RISK-001/goal.md) |
| 💵 **财务应收** | FIN | 2 | [US](./user_stories_fin.md) | [VS](../design/vertical_slice_fin.md) | [GOAL](../verification/VS-FIN-001/goal.md) |
| 📊 **报表分析** | REPT | 2 | [US](./user_stories_rept.md) | [VS](../design/vertical_slice_rept.md) | [GOAL](../verification/VS-REPT-001/goal.md) |
| 📱 **移动端专项** | MOBILE | 1 | [US](./user_stories_mobile.md) | [VS](../design/vertical_slice_mobile.md) | [GOAL](../verification/VS-MOBILE-001/goal.md) |

**合计**: 17个 User Stories

---

## 需求确认

需求看起来可以吗？如果可以，我们可以继续进行设计。

---

*最后更新: 2026-02-05 18:35:00*
