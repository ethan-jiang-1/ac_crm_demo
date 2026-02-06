# intelligent_crm_mgmt 项目规格说明

> **项目定位**: 面向软件集成商的 B2B CRM 系统

---

## 快速导航

| 阶段 | 目录 | 说明 | 入口文件 |
|------|------|------|----------|
| 需求 | [`requirements/`](./requirements/) | 17 US + 35 AC + 3 NFR | [user_stories_core.md](./requirements/user_stories_core.md) |
| 设计 | [`design/`](./design/) | 9 VS + 架构 + 数据模型 | [vertical_slice_core.md](./design/vertical_slice_core.md) |
| 验证 | [`verification/`](./verification/) | TDD策略 + 9 GOAL/SC | [project_structure.md](./verification/project_structure.md) |

### 元数据文件
- [📋 Registry - Artifact ID注册表](./spec_artifacts_registry.md)
- [📊 Dashboard - 项目进度仪表盘](./spec_dashboard.md)
- [⚙️ Variables - 核心变量定义](./spec_variables.md)

---

## 项目概述

**核心业务**: 支持全国分布式销售团队管理，涵盖多品类软件产品目录、复杂收费模型管理；集成 AI 能力实现销售辅助决策、客户风险管控、应收应付账款追踪、业务预测分析。

**目标用户**: 软件集成商的销售、主管、财务、高管

---

## 入口顺序

1. 阅读 `requirements/` 了解业务需求
2. 阅读 `design/` 了解技术设计
3. 阅读 `verification/` 了解TDD策略

---

## 协作模式

- **C2-PARTICIPATE**: 共同讨论关键细节
- **L1-STREAMLINED**: 快速迭代，聚焦核心价值

---

*本规格文档使用 AGENTIC SPEC FORGE 脚手架生成*
