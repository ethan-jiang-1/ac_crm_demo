# ExecSpecMasterConstraints.md

## Canonical Paths（权威位置）
- ExecSpec ROOT (current): `_exec_specs/_current/`
- Allowed:
  - `master/ExecSpecMasterConstraints.md`
  - `master/ExecSpecMasterPlan.md`
  - `master/ExecSpecMasterDashboard.md`
  - `_subplans_non_slice/ExecSpecSubPlan_*.md`
  - `_subplans_slices/<slice_id>/exec_spec_sub_plan.md`
  - `_subplans_slices/<slice_id>/exec_evidence.md`
  - `_iteration_control/work_items.md`
  - `README.md`
- Scratch: `_exec_specs/_current/_scratch/`（编译期临时；Step 5 后清理）
- Reports: `_exec_specs/_current/_reports/`（非权威；仅汇报/巡检）
- Archive (read-only): `_exec_specs/_archive_<ARCHIVE_KEY>/`（`<ARCHIVE_KEY>` = `YYYYMMDD_HHMM`）

## Naming & References（命名与引用）
- `id`: `<PREFIX>-<SN>-NNN`（SN 不为空）
- 相对路径引用；宿主文件路径以 Registry 为准
- 禁止"同上/参考上文"替代必需槽位

## Repo Layout Recognition（目录识别口径）
- Source roots: 
  - `backend/app/` (FastAPI Python)
  - `frontend/src/` (React TypeScript)
  - `mobile/src/` (React Native)
- Test roots:
  - `backend/tests/` (pytest)
  - `frontend/tests/` (vitest)
- Config roots:
  - `backend/` (pyproject.toml, requirements.txt)
  - `frontend/` (package.json, vite.config.ts)

## Scope Guard（编译期边界）
- Compile phase 仅写 `_exec_specs/_current/`
- No dependency install / no code execution / no deploy during compile

## Shared Decisions (SSOT)

### Dependency Policy（全局依赖治理）
- 后端: pip + requirements.txt / pyproject.toml；版本使用 `>=` 范围，关键依赖 pinned
- 前端: npm/pnpm + package-lock.json / pnpm-lock.yaml；版本使用 `^` 允许小版本升级
- 变更边界: slice 禁止私自替换全局依赖，需登记为 Decision Request

### Layout Policy（目录/落点治理）
- 后端模块: `backend/app/{slice_name}/` (按 slice 组织)
- 前端页面: `frontend/src/pages/{slice_name}/`
- 共享组件: `frontend/src/components/common/`
- 禁止在 slice 内新增全局目录惯例（需变更则登记为 Decision Request）

### Decision Policy（同类问题一致性）
- 横切问题统一口径：日志(结构化JSON)、配置(pydantic-settings)、错误处理(统一异常类)、DTO(Pydantic BaseModel)
- 例外登记与裁决入口：`_exec_specs/_current/master/ExecSpecMasterDashboard.md`

### Approved Set（本轮预先批准）
- FastAPI 0.104+ / React 18+ / TypeScript 5.x
- SQLAlchemy 2.0 / Pydantic 2.x
- Ant Design 5.x / React Native Paper

## Config Contract（非敏感）
> 来源：`spec/verification/aictxt.md` (AICTXT-001)

| Key | Meaning | Sensitive | Dev | Test | Prod/其他 | Fail-fast |
|-----|---------|-----------|-----|------|-----------|-----------|
| DATABASE_URL | 数据库连接字符串 | Yes | postgresql://localhost/crm_dev | postgresql://localhost/crm_test | 运行期注入 | 启动时校验 |
| REDIS_URL | Redis连接 | No | redis://localhost:6379/0 | redis://localhost:6379/1 | 运行期注入 | 启动时校验 |
| JWT_SECRET | JWT签名密钥 | Yes | dev-secret-key | test-secret-key | 运行期注入 | 启动时校验 |
| KIMI_API_KEY | Kimi AI服务 | Yes | N/A (mock) | N/A (mock) | 运行期注入 | 延迟校验 |
| LOG_DIR | 日志目录 | No | logs/dev/ | logs/test/ | logs/prod/ | N/A |
| AGENT_ID | 多Agent隔离标识 | No | agent_dev | agent_test | 运行期注入 | N/A |
| NO_DEDICATED_PORTS | 全部使用系统分配/外部配置 | false | n/a | n/a | n/a | 缺失即 fail-fast |

## Change Log
- 2026-02-06 — 初始生成 ExecSpec 编译产物 (Evidence: Build_Exec_Spec_Plans.md Step 5)
- 2026-02-10 — 更新例外登记入口指向 Dashboard
