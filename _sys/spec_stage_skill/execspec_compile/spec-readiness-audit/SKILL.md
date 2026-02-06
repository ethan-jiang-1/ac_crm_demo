---
name: spec-readiness-audit
description: Pre-compile audit for Session 3. Verifies spec/ quality is sufficient before building ExecSpec (SSOT consistency, stage status, verification completeness).
---

# Spec Readiness Audit

> **Scope**: EXECSPEC_COMPILE — Preflight for Build ExecSpec (Session 3)
> **Version**: 0.1.0 | **Created**: 2026-02-05

---

## Purpose

Ensure `spec/` is high-quality enough to compile into ExecSpec.
This audit is **fail-closed**: if any blocking issue exists, do not start Build.

---

## When to Use

- Before running Build ExecSpec (Session 3)
- After large refactors or content reorganizations
- When registry or stage status feels inconsistent

---

## Inputs

- `spec/spec_dashboard.md`
- `spec/spec_artifacts_registry.md`
- `spec/requirements/`, `spec/design/`, `spec/verification/`

---

## Output

- PASS/FAIL report (blocking items + evidence)
- Optional audit report file under `spec/_reports/` or `_reports/`

---

## Usage

```
///spec-readiness-audit
```

---

## Audit Steps (Fail-Closed)

### 1) Stage status gate
- Read `spec/spec_dashboard.md`
- **Required**: Stage 1/2/3 are `REFINED` or `LOCKED`
- If any stage is `INITIALIZED/NOT_STARTED` → **BLOCK**
- Exception: only proceed if user explicitly authorizes a partial compile

### 2) SSOT consistency (all stages)
- Run `///ssot-consistency-audit --stage requirements`
- Run `///ssot-consistency-audit --stage design`
- Run `///ssot-consistency-audit --stage verification`
- Any FAIL → **BLOCK**

### 3) Stage-specific integrity checks (minimum set)

**Requirements**:
- Run `///user-story-format`
- Run `///acceptance-criteria-check`

**Design**:
- Run `///vertical-slice-coverage-check`
- Run `///design-consistency-check` (if VS/SD/DM/UID changed)

**Verification**:
- Run `///goal-sc-coverage-check`
- Run `///registry-consistency-check`

If any check fails → **BLOCK**

### 4) Verification completeness gate
- Confirm `spec/verification/` contains:
  - `project_structure*.md`
  - `aictxt*.md`
  - slice_dir set where each dir has `goal.md` + `sc.md`
- Ensure `|slice_dir| == |VS_NEW|` (VS_CURRENT - VS_ARCHIVED)
- Any mismatch → **BLOCK**

---

## PASS Criteria

- All stages are REFINED/LOCKED (or user explicitly authorizes partial compile)
- SSOT consistency audits PASS
- Stage-specific checks PASS
- Verification completeness PASS

---

## Notes

- This skill does not modify spec content; it only reports
- If BLOCKED, fix issues and rerun this audit before Build ExecSpec
