---
id: AICTXT-001
sn: CORE
---

# AI Context (AI上下文规格) ⚡ TDD主场核心

> 📝 **文档状态**: INITIAL_DRAFT  
> **Artifact ID**: AICTXT-001

---

## Scope / Coverage Boundary（覆盖边界）

### covered_vs
本AICTXT覆盖以下9个垂直切片的实现：
- VS-AUTH-001: 认证授权
- VS-CUST-001: 客户管理
- VS-PROD-001: 产品目录
- VS-QUOT-001: 报价收费
- VS-SALE-001: 销售流程
- VS-RISK-001: 风控预警
- VS-FIN-001: 财务应收
- VS-REPT-001: 报表分析
- VS-MOBILE-001: 移动端专项

### shared_boundary
- 与所有GOAL/SC共享同一技术栈（React + FastAPI）
- 与CONTRACT共享API契约规范
- 与DM共享数据模型定义

---

## Project Profile（Evidence-Based）

| 字段 | 值 | 说明 |
|------|-----|------|
| **项目名** | intelligent_crm_mgmt | 面向软件集成商的B2B CRM |
| **技术栈** | React + TypeScript + FastAPI + Python + PostgreSQL | 前后端分离微服务架构 |
| **执行级别** | L1-STREAMLINED | 快速迭代，聚焦核心价值 |
| **测试策略** | 70/20/10金字塔 | 单元70%/集成20%/E2E10% |
| **核心路径覆盖** | ≥70% | 单元测试覆盖率目标 |

### EDC-DRY-SSOT-SRP (Engineering Discipline Contract: DRY/SSOT/SRP)

- **DRY**: 通用逻辑抽取到共享模块（如auth工具函数、API客户端），禁止复制粘贴相同代码
- **SSOT**: 
  - 需求SSOT: spec/requirements/
  - 设计SSOT: spec/design/
  - 验证SSOT: spec/verification/
  - 代码中通过类型定义引用spec，不重复定义业务规则
- **SRP**: 每个模块/函数/类只负责单一职责（如auth-service只管认证，不处理业务逻辑）

---

## Config Contract (Env Vars)

| 变量名 | 说明 | 示例 | Sensitive | Dev | Test | Fail-fast |
|--------|------|------|-----------|-----|------|-----------|
| DATABASE_URL | 数据库连接字符串 | postgresql://user:pass@localhost/crm | Yes | postgresql://localhost/crm_dev | postgresql://localhost/crm_test | 启动时校验 |
| REDIS_URL | Redis连接 | redis://localhost:6379 | No | redis://localhost:6379/0 | redis://localhost:6379/1 | 启动时校验 |
| JWT_SECRET | JWT签名密钥 | secret-key | Yes | dev-secret-key | test-secret-key | 启动时校验 |
| KIMI_API_KEY | Kimi AI服务 | sk-... | Yes | N/A (mock) | N/A (mock) | 延迟校验 |
| LOG_DIR | 日志目录 | logs/ | No | logs/dev/ | logs/test/ | N/A |
| AGENT_ID | 多Agent隔离标识 | agent_001 | No | agent_dev | agent_test | N/A |

**环境集合**: development, test, production  
**切换方式**: 通过.env文件或环境变量注入，禁止硬编码  
**端口规则**: Dev/Test使用范围端口(8000-8100)，Prod使用固定端口  
**非阻塞启动**: 长驻服务使用supervisord/systemd管理生命周期

---

## Verification Organization

### 验证分工策略
- **单元测试**: 开发人员编写，覆盖业务逻辑和工具函数
- **API契约测试**: 开发人员编写，验证接口输入输出
- **集成测试**: 开发人员编写，关键路径覆盖
- **E2E测试**: QA/开发人员协作，核心用户流程

### Verification Mapping

| Dimension | Primary Verification | Evidence |
|-----------|---------------------|----------|
| 功能正确性 | 单元测试 + API契约测试 | pytest报告 |
| 数据一致性 | 集成测试 | 数据库断言 |
| 权限控制 | API契约测试 | 403/401响应测试 |
| AI准确性 | 集成测试 + 人工验证 | 准确率报告 |
| 性能 | 压力测试 | 响应时间指标 |
| 移动端 | E2E测试 | Playwright报告 |

---

## 技术约束

### 后端约束 (FastAPI)
- Python 3.11+
- 异步优先 (async/await)
- Pydantic 数据验证
- SQLAlchemy 2.0 ORM
- pytest 测试框架

### 前端约束 (React)
- React 18+
- TypeScript 严格模式
- Ant Design 5.x
- React Native (移动端)

---

## 代码规范

### Python
```python
# 类型注解必须
async def get_user(user_id: UUID) -> User:
    ...

# Pydantic模型
class UserCreate(BaseModel):
    phone: str = Field(..., regex=r"^1[3-9]\d{9}$")
    name: str = Field(..., min_length=2)
```

### TypeScript
```typescript
// 严格类型定义
interface Customer {
  id: string;
  name: string;
  level: 'S' | 'A' | 'B' | 'C';
}

// React组件
const CustomerCard: React.FC<CustomerProps> = ({ customer }) => {
  ...
}
```

---

## 测试策略

### 测试金字塔 (70/20/10)
- **单元测试 (70%)**: 业务逻辑、数据模型、工具函数
- **集成测试 (20%)**: 数据库交互、外部服务调用、工作流
- **E2E测试 (10%)**: 用户登录、客户创建-跟进-成交全流程

### 测试命名规范
```python
def test_user_login_with_valid_credentials():
    ...

def test_user_login_with_invalid_password():
    ...
```

### 测试数据管理
- 使用 Factory Boy 生成测试数据
- 每个测试独立，不依赖执行顺序
- 使用事务回滚保持数据库清洁

---

## 核心依赖

### 后端
```txt
fastapi>=0.104.0
uvicorn[standard]
sqlalchemy>=2.0.0
asyncpg
redis
pytest
pytest-asyncio
httpx
```

### 前端
```json
{
  "react": "^18.2.0",
  "typescript": "^5.3.0",
  "antd": "^5.12.0",
  "vitest": "^1.0.0"
}
```

---

## 目录结构约定

```
project_root/
├── backend/
│   ├── app/
│   │   ├── auth/          # 认证模块
│   │   ├── customer/      # 客户模块
│   │   └── ...
│   └── tests/
├── frontend/
│   ├── src/
│   └── e2e/
└── spec/                  # 本脚手架目录
```

---

## Runnable Demo Contract

### 最小启动步骤
1. `cd backend && pip install -r requirements.txt`
2. `cp .env.example .env` 并配置环境变量
3. `pytest tests/` 运行测试验证

### 可观察信号
- **CLI**: pytest测试通过率100%
- **Healthcheck**: `GET /health` 返回200
- **日志**: `tail -f logs/app.log` 无ERROR

---

*最后更新: 2026-02-05 19:20:00*
