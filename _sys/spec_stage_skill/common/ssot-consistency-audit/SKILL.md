---
name: ssot-consistency-audit
description: Stage-level SSOT consistency audit after refactors or before stage closeout. Checks registry ↔ files ↔ dashboard counts and stage boundary drift (requirements/design/verification).
---

# SSOT Consistency Audit

> **Scope**: COMMON — Stage-wide quality audit (Requirements / Design / Verification)
> **Version**: 0.1.0 | **Created**: 2026-02-05

---

## Overview

Use this skill when spec content was reorganized or rewritten and you need to verify SSOT alignment.
It is **fail-closed**: if any mismatch is found, stop stage closeout until fixed.

This skill does **not** invent content; it only audits and reports or requests fixes.

---

## When to Use

- After a refactor or file reorganization
- Before marking a stage as REFINED/LOCKED
- When registry counts and filesystem feel inconsistent
- When you suspect SSOT drift or mixed-stage content

---

## Inputs

- `spec/spec_artifacts_registry.md`
- `spec/spec_dashboard.md`
- Stage directory (`spec/requirements/` or `spec/design/` or `spec/verification/`)

---

## Output

- PASS/FAIL report with findings
- List of mismatches (missing files, unregistered files, duplicate IDs)
- Stage-boundary violations (IDs placed in the wrong stage)
- Recommended next action (fix + re-run)

---

## Usage

```
///ssot-consistency-audit --stage requirements
///ssot-consistency-audit --stage design
///ssot-consistency-audit --stage verification
```

---

## Stage Map (prefix ↔ directory)

- **requirements** → `spec/requirements/` | IDs: `US`, `AC`, `NFR`
- **design** → `spec/design/` | IDs: `VS`, `SD`, `DM`, `UID`, `CONTRACT`
- **verification** → `spec/verification/` | IDs: `STRUCT`, `AICTXT`, `GOAL`, `SC`

---

## Audit Steps (Fail-Closed)

### 1) Registry ↔ File existence
- Read `spec/spec_artifacts_registry.md`
- Filter Stage section (Requirements/Design/Verification)
- For each entry: verify file path exists and contains the ID

**Suggested commands**:
```
rg -n "^## Stage" spec/spec_artifacts_registry.md
rg -n "^-[ ]? (US|AC|NFR|VS|SD|DM|UID|CONTRACT|STRUCT|AICTXT|GOAL|SC)-" spec/spec_artifacts_registry.md
```

### 2) Orphan files (exist but not in registry)
- List all `*.md` files under the stage directory
- Exclude metadata or known non-artifacts (README, _reports, _temp, etc.)
- Any file not referenced by registry → FAIL

**Suggested commands**:
```
rg --files spec/requirements spec/design spec/verification
```

### 3) Duplicate IDs
- Search for repeated artifact IDs across stage files
- Any duplicate IDs in multiple files → FAIL

**Suggested commands**:
```
rg -n "^(#|##)\s+(US|AC|NFR|VS|SD|DM|UID|CONTRACT|STRUCT|AICTXT|GOAL|SC)-" spec
rg -n "^id:\s+(US|AC|NFR|VS|SD|DM|UID|CONTRACT|STRUCT|AICTXT|GOAL|SC)-" spec
```

### 4) Stage boundary violations
- Requirements stage must not contain Design/Verification IDs
- Design stage must not contain Requirements/Verification IDs
- Verification stage must not contain Requirements/Design IDs

If found, mark as **boundary violation** and FAIL.

### 5) Dashboard count consistency
- Read `spec/spec_dashboard.md` counts for the stage
- Compare with registry counts (by prefix)
- Any mismatch → FAIL

---

## Stage-specific checks

### Requirements
- Ensure US/AC/NFR are only in `spec/requirements/`
- Run `///acceptance-criteria-check` and `///user-story-format` when needed

### Design
- Ensure VS/SD/DM/UID/CONTRACT are only in `spec/design/`
- If architecture changed, run `///registry-sync-validator`
- If design drift suspected, run `///separation-of-concerns-check` / `///principle-solid`

### Verification
- Ensure GOAL/SC are in `spec/verification/[slice_id]/goal.md` and `sc.md`
- Run `///goal-sc-coverage-check` and `///registry-consistency-check`

---

## Pass Criteria

- All registry entries resolve to real files containing the ID
- No orphan files
- No duplicate IDs
- No stage boundary violations
- Dashboard counts match registry counts

If any fail: **STOP**, fix issues, then rerun this audit.
