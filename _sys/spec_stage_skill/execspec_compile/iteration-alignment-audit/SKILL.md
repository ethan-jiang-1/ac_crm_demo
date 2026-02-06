---
name: iteration-alignment-audit
description: 在归档或同步后使用，核对 spec/_verification_archive_<ARCHIVE_KEY> 与 _exec_specs/_archive_<ARCHIVE_KEY> 对齐差异（<ARCHIVE_KEY>=YYYYMMDD_HHMM）。
---

# Iteration Alignment Audit

> **Scope**: EXECSPEC_COMPILE — Compile ExecSpec（编译 ExecSpec）
>
> **版本**: 0.1.0 | **创建日期**: 2025-02-03

---

## 1. 描述

只读审计 `YYYYMMDD_HHMM` 归档时间键对齐关系，找出缺失/不一致的归档键，
**不做归档动作、不修复文件**。

---

## 2. 适用场景

- 发现 `spec` 与 `ExecSpec` 归档轮次不一致
- 归档前需要确认归档键对齐
- 排查“看不到对应迭代产物”的问题

---

## 3. 输入

- `spec/`（扫描 `spec/_verification_archive_<ARCHIVE_KEY>/` 目录）
- `_exec_specs/`（扫描 `_exec_specs/_archive_<ARCHIVE_KEY>/` 目录）

---

## 4. 输出

- 对齐审计报告（建议写入 `_exec_specs/_current/_reports/`）
- 结论：`ALIGNED` / `MISSING_SPEC` / `MISSING_EXEC` / `MISMATCHED_MAX`
- 唯一 Next（只给 1 个推荐动作）

---

## 5. 审计步骤（只读）

1. 收集 `spec/` 下所有目录名形如 `spec/_verification_archive_<ARCHIVE_KEY>/` 的 `<ARCHIVE_KEY>` 集合：
   - `<ARCHIVE_KEY>` 匹配 `YYYYMMDD_HHMM`（8位日期 + `_` + 4位时间，24小时制）
2. 收集 `_exec_specs/` 下所有目录名形如 `_exec_specs/_archive_<ARCHIVE_KEY>/` 的 `<ARCHIVE_KEY>` 集合（同上匹配规则）。
3. 对比两侧集合：
   - 缺失清单（spec-only / exec-only）
   - 最新归档键是否一致（按 `YYYYMMDD_HHMM` 字典序）
4. 输出审计报告与唯一 Next：
   - 对齐：建议保持现状
   - 不对齐：建议人工复核后再使用 `archive-rollover`

---

## 6. 禁止项

- 禁止移动/复制/删除任何归档文件
- 禁止触碰 `_exec_specs/_current/`

---

## 7. 快速开始

1. 执行归档键集合对比
2. 生成审计报告
3. 给出唯一 Next
