# Intelligent CRM Management System

> 面向软件集成商的 B2B CRM 系统，支持全国分布式销售团队管理

## 项目结构

```
.
├── backend/          # FastAPI 后端
│   ├── app/         # 应用代码
│   │   ├── api/     # API 路由
│   │   ├── auth/    # 认证模块
│   │   ├── core/    # 核心配置 (config, database)
│   │   ├── models/  # 数据模型
│   │   └── services/# 业务逻辑
│   ├── tests/       # 测试
│   └── alembic/     # 数据库迁移
├── frontend/        # React 前端
│   ├── src/         # 源代码
│   └── src/test/    # 测试
├── spec/            # 规范文档
├── _sys/            # 系统文档
└── _exec_specs/     # 执行规范
```

## 技术栈

- **后端**: FastAPI + Python 3.11+ + SQLAlchemy 2.0 + Pydantic 2.x
- **前端**: React 18 + TypeScript 5.x + Ant Design 5.x
- **数据库**: PostgreSQL 16
- **缓存**: Redis 7
- **测试**: pytest (后端) + vitest (前端)

## 快速开始

### 1. 启动数据库

```bash
make db-start
```

### 2. 安装依赖

```bash
make install
```

### 3. 运行测试

```bash
make test
```

### 4. 启动服务

```bash
# 终端 1 - 后端
make backend

# 终端 2 - 前端
make frontend
```

## 开发规范

- **TDD**: 70/20/10 测试金字塔 (单元/集成/E2E)
- **Traceability**: 所有代码文件需包含 TRACE 注释
- **Git**: 提交信息需包含 SubPlan 引用

## 健康检查

- 后端: http://localhost:8000/health
- API 文档: http://localhost:8000/docs

## 文档

- [规范文档](spec/)
- [执行规范](_exec_specs/_current/)
- [系统文档](_sys/)

---

*TRACE: STRUCT-001, AICTXT-001*
