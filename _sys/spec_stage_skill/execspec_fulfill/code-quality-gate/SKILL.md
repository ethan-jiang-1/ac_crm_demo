---
name: code-quality-gate
description: 在完成功能实现、准备提交或合并前使用，执行测试/覆盖率/Lint/追溯门禁检查，判断是否可合并。
---

# Code Quality Skill

> **Scope**: EXECSPEC_FULFILL — Fulfill ExecSpec（落实 ExecSpec）
>
> **版本**: 0.1.0（占位）| **创建日期**: 2025-11-27

---

## 概述

Code Quality 是代码提交前的质量门禁：

```
┌─────────────────────────────────────────────────────┐
│              ✅ Code Quality Gates                  │
├─────────────────────────────────────────────────────┤
│  测试通过 → 覆盖率 → Lint → GOAL追溯 → 可提交     │
│  (Tests)   (Coverage) (Style) (Trace)  (Commit)   │
└─────────────────────────────────────────────────────┘
```

**核心职责**：
- 质量门禁检查（覆盖率、集成测试）
- 代码规范验证（lint、format）
- GOAL 追溯完整性
- 提交前自检

---

## Gate（spec 驱动）

### 质量门禁阈值

| 指标 | 阈值（来自 Constraints） |
|------|--------------------------|
| 单元测试覆盖率 | 见 ExecSpecMasterConstraints.md |
| 集成测试通过率 | 见 ExecSpecMasterConstraints.md |
| Lint 错误 | 见 ExecSpecMasterConstraints.md |
| GOAL 覆盖 | 见 ExecSpecMasterConstraints.md |

### 检查清单

- [ ] 所有测试通过（无红色）
- [ ] 覆盖率达标（以 Constraints 为准）
- [ ] 无 lint 错误
- [ ] GOAL 注释完整

### 通过标准

- 4 项全部通过（100%）

---

## >> 命令

```
>>quality_gate      # 执行质量门禁检查
>>pre_commit        # 提交前自检
```

---

## Commit Message 规范

```
<type>(<scope>): <subject>

<body>

GOAL: GOAL-XXX-001
```

**Type 类型**：
- `feat`: 新功能
- `fix`: Bug 修复
- `refactor`: 重构
- `test`: 测试
- `docs`: 文档

**示例**：
```
feat(auth): 实现用户登录功能

- 添加登录表单验证
- 集成 JWT token 生成
- 添加单元测试

GOAL: GOAL-AUTH-001
```

---

## 相关 Skills

- **前置**: tdd-red-green-refactor（TDD 循环中）
- **原则**: principle-solid
- **后续**: progress-tracking（更新进度）

---

**TODO**: 待细化质量门禁脚本和自动化检查流程
