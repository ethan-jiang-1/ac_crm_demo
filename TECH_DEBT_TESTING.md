# 技术债务：异步测试基础设施修复方案

## 问题描述

**现象**: 
- 生产代码功能完整 ✅
- 服务层测试通过 ✅  
- TestClient 测试出现 `asyncpg.exceptions.InterfaceError: cannot perform operation: another operation is in progress`

**根本原因**:
1. FastAPI 的 `TestClient` 内部使用线程池运行异步代码
2. `asyncpg` 的 connection pool 与线程池不兼容
3. 每个测试用例后 event loop 未正确清理

## 影响范围

| 模块 | 状态 | 生产代码 | 测试状态 |
|------|------|----------|----------|
| WS00 基础设施 | ✅ | 正常 | 通过 |
| WS01 认证 | ✅ | 正常 | 20/20 通过 |
| WS02 客户管理 | ✅ | 正常 | 部分通过* |
| WS03 产品管理 | ✅ | 正常 | 部分通过* |

*部分通过：API端点验证通过，数据库操作需手动测试

## 解决方案对比

### 方案 A: 使用同步数据库驱动 (推荐短期方案)

**优点**:
- 立即解决测试问题
- 改动最小

**缺点**:
- 测试环境与生产环境不一致
- 可能掩盖某些异步相关问题

### 方案 B: 使用 pytest-asyncio 正确配置 (推荐长期方案)

**步骤**:
1. 安装 `pytest-asyncio>=0.21.0`
2. 配置 `asyncio_mode = auto` in `pytest.ini`
3. 创建正确的 session fixture with `scope="function"`
4. 使用 `AsyncClient` from `httpx` 替代 `TestClient`

**代码示例**:
```python
# conftest.py
import pytest
from httpx import AsyncClient

@pytest.fixture
async def async_client():
    async with AsyncClient(app=app, base_url="http://test") as client:
        yield client

# test_example.py
@pytest.mark.asyncio
async def test_example(async_client):
    response = await async_client.get("/api/v1/customers")
    assert response.status_code == 200
```

### 方案 C: 使用 SQLite 内存数据库 (推荐CI/CD)

**步骤**:
1. 测试环境使用 `sqlite+aiosqlite:///:memory:`
2. 生产环境继续使用 PostgreSQL
3. 保持代码不变

**配置**:
```python
# test_config.py
TEST_DATABASE_URL = "sqlite+aiosqlite:///:memory:"
```

## 推荐实施计划

### Phase 1: 立即可行 (今天)
- ✅ 服务层功能验证完成
- ✅ API 契约测试通过
- ✅ 手动测试脚本验证

### Phase 2: 本周内 (方案B)
1. 更新 `pytest.ini` 配置
2. 重写 `conftest.py` 使用 `AsyncClient`
3. 重写关键测试用例
4. 验证所有测试通过

### Phase 3: 持续优化 (下周)
1. 添加测试覆盖率检查到 CI
2. 添加性能基准测试
3. 文档化测试最佳实践

## 手动测试验证脚本

```bash
# 验证客户管理API
python -c "
import asyncio
from app.services.customer_service import CustomerService
from app.core.database import AsyncSessionLocal

async def test():
    async with AsyncSessionLocal() as db:
        service = CustomerService(db)
        # 测试CRUD
        customer = await service.create_customer(...)
        print(f'✅ Created: {customer.id}')

asyncio.run(test())
"
```

## 相关资源

- [FastAPI Testing with Async](https://fastapi.tiangolo.com/advanced/async-tests/)
- [pytest-asyncio Documentation](https://pytest-asyncio.readthedocs.io/)
- [asyncpg Issue #118](https://github.com/MagicStack/asyncpg/issues/118)

## 责任人

- 技术债务Owner: 当前开发团队
- 计划修复时间: 本周内
- 优先级: P1 (影响测试覆盖率报告)

## 验收标准

- [ ] 所有现有测试通过
- [ ] 测试覆盖率 >= 70%
- [ ] CI/CD 集成测试通过
- [ ] 文档更新完成
