---
name: project-stack-analysis
description: 在编译 ExecSpec 启动前使用，识别项目技术栈、测试框架与环境依赖。
---

# Scaffold Analysis

> **Scope**: EXECSPEC_COMPILE — Compile ExecSpec（编译 ExecSpec）
>
> **版本**: 1.0.0 | **创建日期**: 2025-02-03

---

## 1. 描述

Scaffold Analysis 识别项目的技术栈和依赖上下文，为后续编译 ExecSpec 提供基础信息。

**核心职责**：
- 读取Registry识别项目类型（Node.js/Python/Go）
- 识别测试框架（Jest/Pytest/RSpec/Go test）
- 从SPEC推断环境变量依赖（NFR/GOAL中声明的依赖）
- 识别外部服务依赖（数据库、API、消息队列）

**Why**：
- 避免环境配置遗漏（如dotenv经常被忽视）
- 为environment-config-generator提供输入依据
- 为tdd-round-planning提供技术复杂度上下文

---

## 2. 适用场景

- 编译 ExecSpec Master Plan 前，执行脚手架分析
- **场景A**: 新项目启动 Compile ExecSpec，需要识别技术栈
- **场景B**: 跨项目迁移，需要快速了解技术上下文
- **场景C**: 环境配置缺失，追溯技术依赖

**对应 Build_Exec_Spec_Plans**: Parse Verification Plan

---

## 3. 输入

- `spec/spec_artifacts_registry.md` - Registry文件，包含项目元数据和artifact清单
- `package.json` / `requirements.txt` / `go.mod` - 依赖配置文件

---

## 4. 输出

- `spec/build/scaffold_analysis_report.md` - 脚手架分析报告

**报告包含**:
- 项目类型（Language/Framework/Package Manager）
- 测试框架（Unit/Integration/E2E）
- 环境变量依赖（变量名 + Registry来源）
- 外部服务依赖（数据库/缓存/API）

---

## 5. 执行策略

### 步骤1: 读取Registry识别项目类型
扫描 spec_artifacts_registry.md，提取 project_language/project_framework 字段，推断项目类型（Node.js/Python/Go/Java）

### 步骤2: 识别测试框架
根据依赖配置文件推断：Node.js(jest/mocha) / Python(pytest/unittest) / Go(go test/testify)

### 步骤3: 推断环境变量依赖
从Registry文件提取NFR和GOAL中的环境配置需求（DATABASE_URL, API_KEY等），结合依赖配置文件推断外部服务依赖

**注意**: Compile ExecSpec 阶段发生在编码前，不扫描src/代码

### 步骤4: 识别外部服务依赖
根据依赖列表和环境变量模式推断服务类型：
- 数据库: pg/mysql/psycopg2/gorm + *_URL
- 缓存: redis/memcached
- API: axios/requests + *_KEY

### 步骤5: 生成报告
写入 spec/build/scaffold_analysis_report.md，包含项目类型 + 测试框架 + 环境变量 + 外部服务

---

## 6. 价值

### SPEC组织
- 标准化技术栈识别流程，减少人工遗漏
- 为环境配置生成提供准确依据

### PM/BA
- 快速了解项目技术上下文
- 识别环境配置风险点（如缺少dotenv导致启动失败）

### Dev
- 自动化脚手架分析，避免手动梳理依赖
- 明确环境变量清单，减少"在我机器上能跑"问题

---

## 7. 验收标准（等级中立）

### Baseline（必需）

**检查清单**：
- [ ] 项目类型已识别（Language/Framework/Package Manager）
- [ ] 测试框架已识别（至少 Unit）
- [ ] 环境变量依赖已扫描（变量名 + 来源）
- [ ] 报告已生成（scaffold_analysis_report.md）

### Expanded（当 spec/constraints/AICTXT 明确要求时）

**检查清单**：
- [ ] 测试框架已识别（Unit + Integration/E2E）
- [ ] 外部服务依赖已识别（数据库/缓存/消息队列/API）
- [ ] 依赖配置文件已检查（版本约束/锁文件）
- [ ] 安全性扫描（硬编码凭证检测）
- [ ] 技术债务识别（过时依赖/弃用API）

**通过标准**：
- Baseline 全部通过
- Expanded 仅在 spec/constraints/AICTXT 明确要求时为必需

---

## 8. `///` 命令

```
///project-stack-analysis
```

---

## 相关 SKILLs

- **前置**: 无（这是 Compile ExecSpec 的起点）
- **后续**: environment-config-generator（使用分析报告生成环境配置）
- **后续**: tdd-round-planning（使用技术复杂度评估Round数量）

---
