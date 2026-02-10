# 前端错误上报后端 — 技术方案

> **目标**：前端发生的错误（JS 异常、API 失败、组件崩溃）异步上报给后端，
> 后端写入独立日志文件，开发者无需让用户打开 F12 就能排查问题。
>
> **原则**：不阻塞用户、不影响性能、静默失败、最小改动。

---

## 一、现状分析

### 前端日志（diagnostic.ts）

当前数据流：

```
错误发生 → diagnostic.log() → 内存数组 (≤200条) → localStorage (≤100条) → console.log
                                                                          ↓
                                                                      浏览器关了就没了
```

**存在的问题：**

| 问题 | 影响 |
|------|------|
| 日志只存浏览器本地 | 开发者看不到，用户不会导出给你 |
| 无 `window.onerror` 监听 | JS 运行时异常（如 `Cannot read property of undefined`）完全无记录 |
| 无 `unhandledrejection` 监听 | 异步 Promise 异常（如忘记 catch 的 API 调用）无记录 |
| 无 React ErrorBoundary | 组件渲染崩溃导致白屏，无任何上下文信息 |
| 无法跨用户汇总 | 不知道全国销售团队谁在什么设备/浏览器上碰到了问题 |

### 已有的好基础

| 已有的 | 位置 | 可复用点 |
|--------|------|----------|
| 结构化 LogEntry 格式 | `diagnostic.ts:15-48` | timestamp、level、component、requestId、error stack 结构完整 |
| X-Request-ID 贯穿前后端 | 前端 `api.ts:49`，后端 `middleware/logging.py:77` | 前端生成 → 请求头传递 → 后端日志记录，天然可关联 |
| 后端 rotating file handler | `logging_config.py` | api.log、error.log 已就绪，加一个 frontend.log 即可 |
| 敏感数据脱敏 | `diagnostic.ts:204-217`、`middleware/logging.py:35-52` | 前后端都有 sanitize 逻辑 |

---

## 二、方案设计

### 整体数据流

```
浏览器端                                                     服务端
─────────                                                   ──────

JS异常 / API失败 / 组件崩溃
        │
        ▼
  diagnostic.log()  ←── 现有逻辑不变，继续写 console + localStorage
        │
        ├─ level === 'error' || 'warn'
        │
        ▼
  ErrorReporter 缓冲区
  (内存队列，最多50条)
        │
        ├─ 每 10 秒自动 flush
        ├─ 攒满 5 条立即 flush
        ├─ 页面隐藏时 flush (visibilitychange)
        │
        ▼
  navigator.sendBeacon('/api/v1/logs/frontend', batch)
        │                                              POST /api/v1/logs/frontend
        │                                                      │
        │  (sendBeacon 不可用时 fallback)                        ▼
        ├──→ fetch(url, { keepalive: true })             FastAPI 端点接收
                                                               │
                                                               ▼
                                                        写入 logs/frontend.log
                                                        (独立 rotating file)
```

### 为什么用 sendBeacon

`navigator.sendBeacon()` 是 W3C 标准 API，所有现代浏览器支持（Chrome 39+、Firefox 31+、Safari 11.1+）。它与普通 fetch/XHR 的关键区别：

| 特性 | fetch/XHR | sendBeacon |
|------|-----------|------------|
| 页面关闭时能发出 | 不保证（浏览器可能取消） | **保证**（浏览器排队发送） |
| 阻塞页面卸载 | 如果用同步模式会阻塞 | **不阻塞** |
| 需要处理响应 | 是 | **不需要**（fire-and-forget） |
| 适合场景 | 业务请求 | **日志/埋点上报** |

**Fallback**：极少数环境不支持 sendBeacon 时，用 `fetch` + `keepalive: true`（效果等同）。

---

## 三、后端实现

### 3.1 新增日志文件配置

**文件：`backend/app/core/logging_config.py`**

在现有的 api.log、error.log、database.log 之外，新增一个 `frontend.log`：

```python
FRONTEND_LOG_FILE = LOGS_DIR / "frontend.log"

# 在 setup_logging() 中添加：
frontend_handler = logging.handlers.RotatingFileHandler(
    FRONTEND_LOG_FILE,
    maxBytes=10 * 1024 * 1024,   # 10MB
    backupCount=5,
    encoding='utf-8'
)
frontend_handler.setLevel(logging.DEBUG)
frontend_handler.setFormatter(api_format)   # 复用已有格式

frontend_logger = logging.getLogger("crm.frontend")
frontend_logger.setLevel(logging.DEBUG)
frontend_logger.addHandler(frontend_handler)
frontend_logger.addHandler(error_handler)   # error 级别同时写入 error.log
```

这样：
- `logs/frontend.log` — 前端上报的所有 warn + error
- `logs/error.log` — 同时收到前端 error 级别的日志（和后端 error 在一起）

### 3.2 新增 API 端点

**新建文件：`backend/app/api/v1/frontend_logs.py`**

```python
"""
接收前端错误日志的端点。

设计要点：
- 不需要认证（错误可能发生在登录之前）
- 接收 JSON 数组（批量上报）
- 限制单次最多 20 条、每条最大 4KB（防滥用）
- 只写日志，不入数据库
- 快速返回 204 No Content
"""

from fastapi import APIRouter, Request
from pydantic import BaseModel, Field
from typing import Optional
import logging

logger = logging.getLogger("crm.frontend")

router = APIRouter(prefix="/api/v1/logs", tags=["Frontend Logs"])


class FrontendLogEntry(BaseModel):
    """前端上报的单条日志。"""
    timestamp: str
    level: str = Field(pattern=r'^(warn|error)$')
    component: str = Field(max_length=100)
    message: str = Field(max_length=2000)
    request_id: Optional[str] = None
    url: Optional[str] = Field(None, max_length=500)       # 当前页面 URL
    user_agent: Optional[str] = Field(None, max_length=500)
    user_id: Optional[str] = None                           # 登录用户 ID
    error_name: Optional[str] = Field(None, max_length=200)
    error_message: Optional[str] = Field(None, max_length=2000)
    error_stack: Optional[str] = Field(None, max_length=5000)


class FrontendLogBatch(BaseModel):
    """批量日志上报。"""
    logs: list[FrontendLogEntry] = Field(max_length=20)     # 单次最多 20 条


@router.post("/frontend", status_code=204)
async def receive_frontend_logs(batch: FrontendLogBatch, request: Request):
    """
    接收前端错误日志。

    - 不入数据库，仅写入 logs/frontend.log
    - 返回 204 No Content（sendBeacon 不读响应体）
    """
    client_ip = (
        request.headers.get("x-forwarded-for")
        or request.headers.get("x-real-ip")
        or getattr(request.client, "host", "unknown")
    )

    for entry in batch.logs:
        log_level = logging.WARNING if entry.level == "warn" else logging.ERROR

        # 格式：[请求ID] [IP] [组件] 消息 | 页面URL | 错误详情
        parts = [
            f"[{entry.request_id or '-'}]",
            f"[{client_ip}]",
            f"[{entry.component}]",
            entry.message,
        ]
        if entry.url:
            parts.append(f"| page={entry.url}")
        if entry.user_id:
            parts.append(f"| user={entry.user_id}")
        if entry.error_name:
            parts.append(f"| {entry.error_name}: {entry.error_message or ''}")

        logger.log(log_level, " ".join(parts))

        # error_stack 单独一行，便于阅读
        if entry.error_stack and log_level >= logging.ERROR:
            logger.error(f"[{entry.request_id or '-'}] Stack:\n{entry.error_stack}")

    return None  # 204 No Content
```

### 3.3 注册路由

**文件：`backend/app/main.py`**

```python
from app.api.v1 import frontend_logs as frontend_log_routes
# ...
app.include_router(frontend_log_routes.router)
```

### 3.4 日志输出效果

`logs/frontend.log` 的实际内容长这样：

```
2026-02-10 14:23:01 [WARNING] [crm.frontend] [req-1707556981-a3f2k] [192.168.1.50] [QuoteList] 加载报价列表失败 | page=/quotes?status=pending | user=user-001
2026-02-10 14:23:01 [ERROR] [crm.frontend] [req-1707556981-a3f2k] [192.168.1.50] [API] Error: Request failed with status code 500 | page=/quotes | AxiosError: Request failed with status code 500
2026-02-10 14:23:01 [ERROR] [crm.frontend] [req-1707556981-a3f2k] Stack:
    at QuoteList (QuoteList.tsx:45:12)
    at renderWithHooks (react-dom.development.js:16305:18)
    at mountIndeterminateComponent (react-dom.development.js:20074:13)
2026-02-10 14:25:33 [ERROR] [crm.frontend] [-] [10.0.0.22] [Global] Uncaught TypeError: Cannot read properties of undefined (reading 'name') | page=/customers | user=user-007
```

**关联查找**：看到 `req-1707556981-a3f2k`，直接去 `logs/api.log` 搜同一个 request ID，就能找到后端处理这个请求时发生了什么。

---

## 四、前端实现

### 4.1 错误上报器

**新建文件：`frontend/src/services/errorReporter.ts`**

```typescript
/**
 * 前端错误上报服务
 *
 * 收集 warn/error 级别的日志，攒批后用 sendBeacon 异步发给后端。
 * 不阻塞用户操作，发送失败静默丢弃。
 */

interface ReportEntry {
  timestamp: string;
  level: 'warn' | 'error';
  component: string;
  message: string;
  request_id?: string;
  url: string;
  user_agent: string;
  user_id?: string;
  error_name?: string;
  error_message?: string;
  error_stack?: string;
}

class ErrorReporter {
  private buffer: ReportEntry[] = [];
  private readonly MAX_BUFFER = 50;
  private readonly FLUSH_INTERVAL = 10_000;    // 10 秒
  private readonly FLUSH_THRESHOLD = 5;        // 攒满 5 条立即发
  private readonly ENDPOINT = '/api/v1/logs/frontend';
  private readonly DEDUP_WINDOW = 60_000;      // 同一错误 1 分钟内只报一次
  private recentErrors = new Map<string, number>();  // message → last report time
  private timer: ReturnType<typeof setInterval> | null = null;

  start() {
    // 定时 flush
    this.timer = setInterval(() => this.flush(), this.FLUSH_INTERVAL);

    // 页面隐藏时 flush（用户切 tab 或关闭页面）
    document.addEventListener('visibilitychange', () => {
      if (document.visibilityState === 'hidden') {
        this.flush();
      }
    });
  }

  stop() {
    if (this.timer) {
      clearInterval(this.timer);
      this.timer = null;
    }
    this.flush();
  }

  /**
   * 加入上报队列。由 diagnostic.log() 在 level 为 warn/error 时调用。
   */
  report(entry: Omit<ReportEntry, 'url' | 'user_agent' | 'user_id'>) {
    // 去重：同一 message 1 分钟内只报一次
    const dedupeKey = `${entry.component}:${entry.message}`;
    const lastTime = this.recentErrors.get(dedupeKey);
    const now = Date.now();
    if (lastTime && now - lastTime < this.DEDUP_WINDOW) {
      return;  // 跳过重复
    }
    this.recentErrors.set(dedupeKey, now);

    // 清理过期的去重记录
    if (this.recentErrors.size > 200) {
      for (const [key, time] of this.recentErrors) {
        if (now - time > this.DEDUP_WINDOW) this.recentErrors.delete(key);
      }
    }

    // 补充上下文
    const fullEntry: ReportEntry = {
      ...entry,
      url: window.location.href,
      user_agent: navigator.userAgent,
      user_id: this.getUserId(),
    };

    this.buffer.push(fullEntry);

    // 超限截断
    if (this.buffer.length > this.MAX_BUFFER) {
      this.buffer = this.buffer.slice(-this.MAX_BUFFER);
    }

    // 达到阈值立即发送
    if (this.buffer.length >= this.FLUSH_THRESHOLD) {
      this.flush();
    }
  }

  /**
   * 发送缓冲区内容到后端
   */
  private flush() {
    if (this.buffer.length === 0) return;

    const batch = this.buffer.splice(0);  // 取出并清空
    const payload = JSON.stringify({ logs: batch });

    // 优先 sendBeacon（页面关闭时也能发出去）
    if (navigator.sendBeacon) {
      const blob = new Blob([payload], { type: 'application/json' });
      const sent = navigator.sendBeacon(this.ENDPOINT, blob);
      if (!sent) {
        // sendBeacon 队列满了，降级为 fetch
        this.fetchFallback(payload);
      }
    } else {
      this.fetchFallback(payload);
    }
  }

  /**
   * sendBeacon 不可用时的降级方案
   */
  private fetchFallback(payload: string) {
    try {
      fetch(this.ENDPOINT, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: payload,
        keepalive: true,  // 页面卸载时也能发
      }).catch(() => {
        // 静默失败，不影响用户
      });
    } catch {
      // 静默失败
    }
  }

  private getUserId(): string | undefined {
    try {
      const info = localStorage.getItem('userInfo');
      if (info) {
        const parsed = JSON.parse(info);
        return parsed.id?.toString();
      }
    } catch { /* ignore */ }
    return undefined;
  }
}

export const errorReporter = new ErrorReporter();
```

### 4.2 对接现有 diagnostic.ts

**修改文件：`frontend/src/services/diagnostic.ts`**

在现有 `log()` 方法中，当 level 是 warn 或 error 时，调用 errorReporter：

```typescript
import { errorReporter } from './errorReporter';

// 在 log() 方法末尾、return entry 之前加：
if (level === 'warn' || level === 'error') {
  errorReporter.report({
    timestamp: entry.timestamp,
    level,
    component,
    message,
    request_id: entry.requestId,
    error_name: entry.error?.name,
    error_message: entry.error?.message,
    error_stack: entry.error?.stack,
  });
}
```

改动量：**加 ~10 行**，不改现有逻辑。

### 4.3 全局错误捕获

**新建文件：`frontend/src/services/globalErrorHandler.ts`**

当前前端没有任何全局错误捕获。这是最大的盲区。

```typescript
import { diagnostic } from './diagnostic';

/**
 * 注册全局错误捕获。在 main.tsx 中调用一次。
 */
export function setupGlobalErrorHandlers() {

  // 1. 同步 JS 异常（如 TypeError: Cannot read property 'x' of undefined）
  window.onerror = (message, source, lineno, colno, error) => {
    diagnostic.log('Global', String(message), 'error', {
      error: {
        name: error?.name || 'Error',
        message: String(message),
        stack: error?.stack,
        code: `${source}:${lineno}:${colno}`,
      },
    });
    return false;  // 不阻止默认的 console 输出
  };

  // 2. 未捕获的 Promise rejection
  window.addEventListener('unhandledrejection', (event) => {
    const error = event.reason;
    diagnostic.log('Global', `Unhandled Promise: ${error?.message || error}`, 'error', {
      error: {
        name: error?.name || 'UnhandledRejection',
        message: error?.message || String(error),
        stack: error?.stack,
      },
    });
  });
}
```

### 4.4 React ErrorBoundary

**新建文件：`frontend/src/components/ErrorBoundary.tsx`**

当 React 组件渲染崩溃（白屏）时捕获错误并上报：

```tsx
import { Component } from 'react';
import type { ReactNode, ErrorInfo } from 'react';
import { Button, Result } from 'antd';
import { diagnostic } from '@/services/diagnostic';

interface Props { children: ReactNode; }
interface State { hasError: boolean; error?: Error; }

export default class ErrorBoundary extends Component<Props, State> {
  state: State = { hasError: false };

  static getDerivedStateFromError(error: Error): State {
    return { hasError: true, error };
  }

  componentDidCatch(error: Error, info: ErrorInfo) {
    diagnostic.log('ErrorBoundary', `组件崩溃: ${error.message}`, 'error', {
      error: {
        name: error.name,
        message: error.message,
        stack: info.componentStack || error.stack,
      },
    });
    // diagnostic.log 会自动触发 errorReporter.report()
    // errorReporter 会在下一个 flush 周期用 sendBeacon 发给后端
  }

  render() {
    if (this.state.hasError) {
      return (
        <Result
          status="error"
          title="页面出错了"
          subTitle={this.state.error?.message}
          extra={
            <Button type="primary" onClick={() => {
              this.setState({ hasError: false });
              window.location.reload();
            }}>
              刷新页面
            </Button>
          }
        />
      );
    }
    return this.props.children;
  }
}
```

### 4.5 入口注册

**修改文件：`frontend/src/main.tsx`**

```tsx
import { setupGlobalErrorHandlers } from './services/globalErrorHandler';
import { errorReporter } from './services/errorReporter';

// 在 ReactDOM.createRoot 之前
setupGlobalErrorHandlers();
errorReporter.start();
```

**修改文件：`frontend/src/App.tsx`**

```tsx
import ErrorBoundary from './components/ErrorBoundary';

// 包在 Layout 外层
<BrowserRouter>
  <ErrorBoundary>
    <Layout>
      <Routes>...</Routes>
    </Layout>
  </ErrorBoundary>
</BrowserRouter>
```

---

## 五、上报内容规范

### 什么会被上报

| 来源 | 触发条件 | 示例 |
|------|----------|------|
| `window.onerror` | JS 运行时异常 | `TypeError: Cannot read properties of undefined` |
| `unhandledrejection` | 未 catch 的 Promise 错误 | 忘记 catch 的 API 调用 |
| ErrorBoundary | React 组件渲染崩溃 | JSX 里访问了 null 的属性导致白屏 |
| axios interceptor | API 请求 4xx/5xx | 后端返回 500、接口超时、网络断开 |
| 页面组件 | 手动 `diagnostic.log(…, 'error')` | 各页面 catch 块里已有的错误记录 |

### 什么不上报

| 级别 | 处理 |
|------|------|
| `debug` | 仅 console + localStorage |
| `info` | 仅 console + localStorage |
| API 正常响应 (2xx) | 不上报 |

### 单条上报结构

```json
{
  "timestamp": "2026-02-10T14:23:01.456Z",
  "level": "error",
  "component": "QuoteList",
  "message": "加载报价列表失败",
  "request_id": "req-1707556981-a3f2k",
  "url": "http://localhost:3000/quotes?status=pending",
  "user_agent": "Mozilla/5.0 ...",
  "user_id": "1",
  "error_name": "AxiosError",
  "error_message": "Request failed with status code 500",
  "error_stack": "at QuoteList (QuoteList.tsx:45:12)\n..."
}
```

---

## 六、防滥用设计

| 手段 | 位置 | 说明 |
|------|------|------|
| **去重** | 前端 errorReporter | 同一 component + message，1 分钟内只报一次 |
| **缓冲区上限** | 前端 errorReporter | 最多缓存 50 条，超出丢弃最早的 |
| **批量大小限制** | 后端 Pydantic 校验 | 单次最多 20 条 |
| **字段长度限制** | 后端 Pydantic 校验 | message ≤ 2000字符，stack ≤ 5000字符 |
| **日志轮转** | 后端 RotatingFileHandler | 单文件 10MB，保留 5 个历史文件（共 50MB 上限） |
| **不需要认证** | 后端端点设计 | 错误可能发生在登录前，端点必须公开 |
| **不入数据库** | 后端端点设计 | 纯文件日志，避免 DB 被日志写满 |

---

## 七、文件变更清单

### 新增文件（4 个）

| 文件 | 行数 | 用途 |
|------|:---:|------|
| `backend/app/api/v1/frontend_logs.py` | ~60 | 接收端点 + Pydantic 模型 |
| `frontend/src/services/errorReporter.ts` | ~120 | sendBeacon 批量上报 |
| `frontend/src/services/globalErrorHandler.ts` | ~30 | window.onerror + unhandledrejection |
| `frontend/src/components/ErrorBoundary.tsx` | ~45 | React 组件崩溃捕获 + 用户友好的错误页 |

### 修改文件（4 个）

| 文件 | 改动量 | 内容 |
|------|:---:|------|
| `backend/app/main.py` | +2 行 | import + include_router |
| `backend/app/core/logging_config.py` | +12 行 | 新增 frontend_handler + frontend_logger |
| `frontend/src/services/diagnostic.ts` | +10 行 | log() 末尾对接 errorReporter |
| `frontend/src/main.tsx` | +3 行 | setupGlobalErrorHandlers() + errorReporter.start() |
| `frontend/src/App.tsx` | +3 行 | ErrorBoundary 包裹 |

### 新增日志文件

| 文件 | 用途 |
|------|------|
| `logs/frontend.log` | 前端上报的 warn/error（自动创建） |

---

## 八、排查流程示例

用户说"报价页面打不开"，排查步骤：

```
1. 看 logs/frontend.log，搜最近的 error
   → 找到：[req-xxx] [QuoteList] 加载报价列表失败 | AxiosError: 500

2. 拿到 request ID req-xxx，去 logs/api.log 搜
   → 找到：[req-xxx] → POST /api/v1/quotes from 192.168.1.50
   → 找到：[req-xxx] ← 500 Internal Server Error | 120.5ms

3. 去 logs/error.log 搜 req-xxx
   → 找到：[req-xxx] IntegrityError: duplicate key value violates...
   → 根因定位完毕
```

**全程不需要联系用户、不需要让用户打开 F12、不需要远程桌面。**
