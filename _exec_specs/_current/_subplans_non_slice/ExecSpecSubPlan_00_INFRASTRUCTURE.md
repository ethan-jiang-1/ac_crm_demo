# ExecSpecSubPlan_00_INFRASTRUCTURE.md

## 元信息
- Summary: 搭建项目基础设施、工具链与 TDD 环境
- Confidence Threshold: HIGH
- SubPlan Type: INFRASTRUCTURE
- Primary Goal: STRUCT-001 / AICTXT-001
- Estimated Rounds: 3-4

## 📚 必读文档
- `spec/verification/project_structure.md` (STRUCT-001)
- `spec/verification/aictxt.md` (AICTXT-001)

## Goal（目标）
- What: 建立可运行的开发环境、测试工具链与项目结构
- Why: 为后续所有 slice 开发提供统一的基础设施
- Boundary / Out of Scope: 不实现业务逻辑；仅搭建环境与工具
- Tech Stack Baseline (from STRUCT/AICTXT): 
  - 后端: FastAPI + Python 3.11 + SQLAlchemy 2.0 + Pydantic 2.x
  - 前端: React 18 + TypeScript 5.x + Ant Design 5.x
  - 测试: pytest (后端) / vitest (前端)
- TDD Tooling & Env (from AICTXT):
  - pytest + pytest-asyncio
  - 测试数据: Factory Boy
  - 覆盖率: coverage.py

## Strategy（手段）
- Strategy Summary: 按 Verify→Provision→Validate 三步走，确保工具链就绪
- Key Decisions / Constraints:
  - 使用 pip + requirements.txt 管理 Python 依赖
  - 使用 npm/pnpm 管理前端依赖
  - 数据库使用 PostgreSQL，缓存使用 Redis
- Integration Points:
  - 与所有后续 slice SubPlan 集成
- Risks & Recovery Signals:
  - 风险: 数据库/Redis 连接失败 → 恢复: 检查配置，使用 Docker 启动本地实例
- Toolchain Ownership (Verify/Provision/Validate):
  - Python 环境: pyenv/venv
  - Node 环境: nvm
  - 数据库: Docker PostgreSQL/Redis
- TDD Setup Plan (tools/env/data):
  - pytest 配置
  - 测试数据库隔离
  - Factory Boy 数据工厂

## Acceptance（验收）
- DoD (Pass):
  - `pytest tests/` 能运行（即使无测试也通过）
  - `npm run test` 能运行（前端）
  - 数据库连接正常
- Failure Signals:
  - 依赖安装失败
  - 数据库连接失败
- Evidence Shape:
  - pytest 输出截图
  - 健康检查 API 响应
- Toolchain Ready Check (Verify→Provision→Validate):
  - Python 3.11+ 可用
  - Node 18+ 可用
  - PostgreSQL/Redis 可连接
- TDD Ready Check:
  - pytest 配置完成
  - 测试数据库可写入

## Runnable Demo Gate
- Run (TDD smoke, reference AICTXT run entry):
  - `cd backend && pip install -r requirements.txt && pytest tests/ -v`
  - `cd frontend && npm install && npm run test`
- Observe:
  - pytest: 无错误，至少 0 passed (或已有的测试通过)
  - npm: 测试框架运行正常
- Evidence:
  - 命令输出记录到 Dashboard

## SSOT Backfill
- Backfill Facts: 无

## STRUCT Snapshot (expanded)
- Source: `spec/verification/project_structure.md`
- Condensed: no
- Reason: N/A
- Key Facts:
  - 目录结构: backend/app/, frontend/src/, mobile/src/
  - TDD策略: 70/20/10 测试金字塔
- Detail Pointers: `spec/verification/project_structure.md` § 目录结构约定

## AICTXT Snapshot (expanded)
- Source: `spec/verification/aictxt.md`
- Condensed: no
- Reason: N/A
- Key Facts:
  - 后端: FastAPI 0.104+, Python 3.11+, Pydantic 2.x
  - 前端: React 18+, TypeScript 5.x, Ant Design 5.x
  - 测试: pytest, pytest-asyncio
- Detail Pointers: `spec/verification/aictxt.md` § 技术约束

## Config Contract Snapshot (expanded)
- Source: `spec/verification/aictxt.md`
- Condensed: no
- Reason: N/A
- Key Facts:
  - DATABASE_URL: 数据库连接 (Sensitive, Dev: postgresql://localhost/crm_dev)
  - REDIS_URL: Redis连接 (Dev: redis://localhost:6379/0)
  - JWT_SECRET: JWT签名密钥 (Sensitive)
  - LOG_DIR: 日志目录 (Dev: logs/dev/)
- Detail Pointers: `spec/verification/aictxt.md` § Config Contract

## Toolchain Baseline Snapshot (expanded)
- Source: `spec/verification/aictxt.md`
- Condensed: no
- Reason: N/A
- Key Facts:
  - 后端依赖: fastapi>=0.104.0, uvicorn, sqlalchemy>=2.0.0, asyncpg, redis, pytest
  - 前端依赖: react^18.2.0, typescript^5.3.0, antd^5.12.0, vitest^1.0.0
- Detail Pointers: `spec/verification/aictxt.md` § 核心依赖

## GOAL_COVERAGE + 注释指引
- related_goal: STRUCT-001, AICTXT-001
- related_vs: N/A (基础设施)

## Code Trace（Session 4）
- Core files:
  - `backend/requirements.txt`
  - `backend/pytest.ini`
  - `frontend/package.json`
  - `frontend/vitest.config.ts`

- Canonical Block (Multi-goal):
  - N/A

## Runtime Variables Binding（Session 4）
- Reference: Dashboard `EFFECTIVE_POLICY`
- Policy Notes (from AICTXT): 
  - 端口范围: Dev/Test 8000-8100
  - 非阻塞启动: 使用 supervisord/systemd
- Policy Actions Table:
  | AICTXT Key | Action | Rationale / Evidence Pointer |
  |------------|--------|------------------------------|
  | DATABASE_URL | 验证连接字符串格式与连通性 | 启动时校验 |
  | REDIS_URL | 验证 Redis 连通性 | 启动时校验 |
  | JWT_SECRET | 生成/验证测试用密钥 | Dev/Test 使用固定测试密钥 |
  | KIMI_API_KEY | Mock 服务 | Dev/Test 使用 Mock |
  | LOG_DIR | 创建目录结构 | 启动时创建 |
  | AGENT_ID | 默认 dev | Dev 环境标识 |
  | NO_DEDICATED_PORTS | 使用系统分配 | 遵循 AICTXT |

## Code Size Gate（Session 4）
- `>600` 评估：NO
- `>800` 必须分拆：NO

## SubPlan 启动协议（Session 4）⭐ SUBPLAN_START_PROTOCOL
- 未提交变更收尾提交（如可提交）：检查并提交未提交变更
- 既有实现 delta 自检（DRY 守卫）：检查是否已有基础设施；NO_DELTA 时记录不修改
- Dashboard Start 记录：写入 Progress Snapshot

## Round 计划
- Round 1 (Toolchain readiness: Verify/Provision/Validate): 
  - 验证 Python 3.11+ / Node 18+ 可用
  - 验证 Docker 可用（用于 PostgreSQL/Redis）
- Round 2 (Project structure + dependency baseline):
  - 创建 backend/frontend 目录结构
  - 生成 requirements.txt / package.json
  - 安装依赖
- Round 3 (TDD smoke run):
  - 配置 pytest / vitest
  - 创建最小测试示例并运行
  - 验证数据库连接
- Round 4 (Health check & evidence):
  - 实现 `/health` API
  - 记录证据到 Dashboard

## 交付工件 × Evidence
- 项目目录结构 → 文件树截图
- requirements.txt / package.json → Git 提交
- 测试运行输出 → Dashboard 记录

## SubPlan 完结协议（Session 4）⭐ SUBPLAN_COMPLETION_PROTOCOL
- DASHBOARD_UPDATE: 更新 Progress Snapshot 为 completed
- TESTS: pytest/vitest 运行通过
- EVIDENCE: 健康检查 API 可访问
- NEXT: 进入 WS01 (AUTH SubPlan)
