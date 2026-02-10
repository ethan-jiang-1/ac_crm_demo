# Intelligent CRM Management System

> 面向软件集成商的 B2B CRM 系统，支持全国分布式销售团队管理

## 项目结构

```
.
├── backend/          # FastAPI 后端
│   ├── app/         # 应用代码
│   │   ├── api/     # API 路由 (v1/)
│   │   ├── auth/    # 认证模块 (SMS + JWT)
│   │   ├── core/    # 核心配置 (config, database, security)
│   │   ├── models/  # SQLAlchemy 数据模型
│   │   ├── services/# 业务逻辑层
│   │   └── middleware/ # 请求日志中间件
│   ├── tests/       # pytest 测试
│   ├── scripts/     # 建表、种子数据、诊断脚本
│   └── alembic/     # 数据库迁移 (待生成)
├── frontend/        # React + TypeScript 前端
│   └── src/
│       ├── pages/       # 页面组件
│       ├── components/  # 通用组件
│       ├── services/    # API 客户端 (axios)
│       └── test/        # vitest 测试
├── spec/            # 规范文档 (ASF 框架)
├── docker-compose.yml  # PostgreSQL 16 + Redis 7
└── scripts/
    ├── start_all.sh     # 一键启动 (支持 --dev 跳过认证)
    └── start_dev.sh     # 一键启动 (自动选择端口)
```

## 技术栈

- **后端**: FastAPI + Python 3.11+ + SQLAlchemy 2.0 async + Pydantic 2.x
- **前端**: React 18 + TypeScript 5.3 + Ant Design 5.12 + Vite 5
- **数据库**: PostgreSQL 16 + Redis 7 (本地安装)
- **测试**: pytest + pytest-asyncio (后端) / vitest (前端)

## 快速开始

### 1. 确认数据库

PostgreSQL 和 Redis 为本地安装，确认服务在运行：

```bash
pg_isready                        # PostgreSQL
redis-cli ping                    # Redis
```

### 2. 安装依赖

```bash
# 后端
cd backend && python3 -m venv venv && source venv/bin/activate && pip install -r requirements.txt

# 前端
cd frontend && npm install
```

### 3. 初始化数据 (可选)

```bash
cd backend && source venv/bin/activate
python scripts/create_tables.py       # 建表
python scripts/seed_enhanced.py       # 导入种子数据 (最全)
# 或
python scripts/seed_complete.py       # 幂等种子数据 (可重复执行)
```

### 4. 启动服务

```bash
# 开发模式 — 跳过认证，推荐日常开发使用
./scripts/start_all.sh --dev
# 或
./scripts/start_dev.sh

# 正常模式 — 需要 SMS 登录
./scripts/start_all.sh

# 手动启动
cd backend && source venv/bin/activate && uvicorn app.main:app --reload --port 8000
cd frontend && npm run dev   # 默认 3000，端口占用会自动递增
```

端口自动选择：后端 8000-8100，前端 3000-3100，启动后终端会显示实际端口。

```bash
# 停止所有服务
./scripts/stop_all.sh
```

### 日志

启动后日志在 `logs/` 目录：
- `backend_console.log` — 后端 uvicorn 输出
- `frontend_console.log` — 前端 vite 输出
- `api.log` — API 请求日志
- `error.log` — 错误日志

### 5. 运行测试

```bash
# 后端
cd backend && source venv/bin/activate && python -m pytest tests/ -v

# 前端
cd frontend && npm run test
```

## 健康检查

- API 文档: http://localhost:8000/docs
- 健康检查: http://localhost:8000/health
- 系统诊断: `cd backend && python scripts/diagnose_system.py`

## 文档

- [规范文档](spec/) — 需求、设计、验证
- [执行规范](_exec_specs/_current/) — 实施计划

---

*TRACE: STRUCT-001, AICTXT-001*
