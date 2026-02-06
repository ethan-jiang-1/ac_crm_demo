---
name: execspec-execution-readiness-audit
description: Pre-execution audit for Session 4. Ensures ExecSpec package, dashboard, traceability, and infra/toolchain readiness are in place before code execution.
---

# ExecSpec Execution Readiness Audit

> **Scope**: EXECSPEC_FULFILL — Preflight before execution (Session 4)
> **Version**: 0.1.0 | **Created**: 2026-02-05

---

## Purpose

Verify that ExecSpec and execution prerequisites are ready **before** writing code.
This audit is **fail-closed**: any blocking issue stops execution.

---

## When to Use

- Before starting or resuming Session 4
- After rebuilding ExecSpec
- After large infra/toolchain changes

---

## Inputs

- `_exec_specs/_current/master/ExecSpecMasterPlan.md`
- `_exec_specs/_current/master/ExecSpecMasterDashboard.md`
- `_exec_specs/_current/master/ExecSpecMasterConstraints.md`
- `_exec_specs/_current/_subplans_*`
- `spec/verification/` (traceability validation)

---

## Output

- PASS/FAIL with blockers and evidence
- Optional report under `_exec_specs/_current/_reports/`

---

## Usage

```
///execspec-execution-readiness-audit
```

---

## Audit Steps (Fail-Closed)

### 1) ExecSpec package completeness
- Required files exist under `_exec_specs/_current/`:
  - `master/ExecSpecMasterPlan.md`
  - `master/ExecSpecMasterDashboard.md`
  - `master/ExecSpecMasterConstraints.md`
  - `_subplans_non_slice/ExecSpecSubPlan_*.md`
  - `_subplans_slices/<slice_id>/exec_spec_sub_plan.md` + `exec_evidence.md`
  - `_iteration_control/work_items.md`
  - `README.md`
- Missing any → **BLOCK**

### 2) Post-Compile Inspect gate
- Confirm Inspect PASS (check latest `Progress Snapshot` or re-run Inspect)
- If Inspect FAIL/unknown → **BLOCK**

### 3) Dashboard readiness
- `Progress Snapshot` has valid `Next` and `Evidence`
- No duplicate status source files
- If missing → **BLOCK**

### 4) Traceability readiness
- For next SubPlan, Traceability Contract exists and includes:
  `SUBPLAN_REF / US_LIST / AC_LIST / GOAL_ID / SC_REF / SLICE_ID / TARGET_FILES`
- If missing → **BLOCK**

### 5) Infra/toolchain readiness
- If INFRA SubPlan exists, confirm its Runnable Demo / Toolchain Ready checks are complete
- If INFRA status unknown → **BLOCK**

### 6) Git readiness (Session 4)
- `git --version` works
- `git rev-parse --is-inside-work-tree` true
- `.gitignore` exists
- At least 1 commit exists
- If any missing → **BLOCK**

---

## PASS Criteria

- ExecSpec package complete
- Inspect PASS confirmed
- Dashboard `Progress Snapshot` valid
- Traceability contract ready for next SubPlan
- Toolchain ready if required
- Git ready

---

## Notes

- This skill does **not** edit code; it only checks readiness
- If BLOCKED, fix issues and rerun this audit before execution
