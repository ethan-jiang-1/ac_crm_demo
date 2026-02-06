---
artifact_id: AICTXT-001
status: INITIAL_DRAFT
---

# AI Context (AI上下文规格) ⚡ TDD主场核心

> 📝 **文档状态**: INITIAL_DRAFT  
> **Artifact ID**: AICTXT-001

---

## 项目概述

**项目名称**: intelligent_crm_mgmt
**技术栈**: React + TypeScript + FastAPI + Python + PostgreSQL
**架构**: 微服务 + 前后端分离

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

### 测试命名规范
```python
# 测试函数命名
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

## Config Contract (Env Vars)

| 变量名 | 说明 | 示例 |
|--------|------|------|
| DATABASE_URL | 数据库连接字符串 | postgresql://... |
| REDIS_URL | Redis连接 | redis://localhost:6379 |
| JWT_SECRET | JWT签名密钥 | secret-key |
| KIMI_API_KEY | Kimi AI服务 | sk-... |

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

*最后更新: 2026-02-05 01:30:00*
