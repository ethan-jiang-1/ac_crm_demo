# 全栈项目启动体验改进记录

> 基于本 CRM 项目（Python FastAPI + React）的实际踩坑经验，提炼为可复用的改进建议。
> 记录真实问题、分析原因、给出可参考的解决方案。

---

## 一、问题 1：启动脚本碎片化

### 实际现象
本项目经历了以下脚本的演变：
```bash
start_all.sh          # 最初版本
start_all.sh --dev    # 增加开发模式参数
start_dev.sh          # 快捷方式
stop_all.sh           # 停止脚本
```

**实际困扰**：
- 用户不知道用哪个脚本
- `./start_dev.sh` 启动的服务，`./stop_all.sh` 有时无法正确识别
- 新成员需要问"应该用哪个脚本启动"

### 问题分析
- 脚本职责不清晰
- 启动和停止没有配对关系
- 没有统一的状态管理（PID 文件不一致）

### 建议方案
**统一为单入口脚本**：
```bash
./run.sh start      # 正常启动
./run.sh dev        # 开发模式（等价于 start:dev）
./run.sh stop       # 停止（能停止任何方式启动的）
./run.sh status     # 查看状态
./run.sh logs       # 查看日志
```

**关键实现**：
- 使用 `.run/pids` 文件记录 PID + 端口
- 停止时优先读 PID 文件，失败则回退到端口扫描
- 所有命令共享同一个配置（端口、日志路径等）

### 参考代码片段
```bash
#!/bin/bash
# run.sh - 统一入口

CONFIG_FILE=".run/config"
PIDS_FILE=".run/pids"

# 加载或初始化配置
load_config() {
    if [ ! -f "$CONFIG_FILE" ]; then
        mkdir -p .run
        echo "BACKEND_PORT=8000" > "$CONFIG_FILE"
        echo "FRONTEND_PORT=3001" >> "$CONFIG_FILE"
    fi
    source "$CONFIG_FILE"
}

start() {
    load_config
    # 检查端口是否被占用（包括非本项目进程）
    if lsof -i :$BACKEND_PORT >/dev/null 2>&1; then
        echo "端口 $BACKEND_PORT 被占用，尝试自动停止..."
        stop
        sleep 1
    fi
    
    # 启动并记录 PID
    cd backend && uvicorn app.main:app --port $BACKEND_PORT &
    echo "BACKEND_PID=$!" > "$PIDS_FILE"
    
    cd frontend && npm run dev -- --port $FRONTEND_PORT &
    echo "FRONTEND_PID=$!" >> "$PIDS_FILE"
}

stop() {
    # 先尝试 PID 文件
    if [ -f "$PIDS_FILE" ]; then
        source "$PIDS_FILE"
        [ -n "$BACKEND_PID" ] && kill $BACKEND_PID 2>/dev/null
        [ -n "$FRONTEND_PID" ] && kill $FRONTEND_PID 2>/dev/null
        rm -f "$PIDS_FILE"
    fi
    
    # 再按端口清理残留（处理崩溃后未清理的情况）
    load_config
    lsof -t -i :$BACKEND_PORT | xargs kill -9 2>/dev/null || true
    lsof -t -i :$FRONTEND_PORT | xargs kill -9 2>/dev/null || true
}

# ... status, logs 等命令
case $1 in
    start|dev) start ;;  
    stop) stop ;;
    status) status ;;
    logs) logs ;;
esac
```

---

## 二、问题 2：端口漂移导致配置混乱

### 实际现象
本项目 `start_all.sh` 实现了自动端口查找：
```bash
find_free_port() {
    for port in $(seq 8000 8100); do
        if ! lsof -i :$port >/dev/null; then
            echo $port
            return
        fi
    done
}
```

**实际困扰**：
- 第一次启动用 8000/3001
- 崩溃重启后变成 8001/3002
- 前端 Vite proxy 配置还是 8000，导致 API 404
- 浏览器书签失效
- 前后端端口不匹配

### 问题分析
- 自动漂移看似方便，实则破坏确定性
- 配置分散（脚本里一个端口，前端配置里一个端口）
- 没有机制保持前后端端口同步

### 建议方案
**固定端口 + 冲突时明确失败**：
```bash
#!/bin/bash
# 固定端口
BACKEND_PORT=8000
FRONTEND_PORT=3001

# 启动前检查
for port in $BACKEND_PORT $FRONTEND_PORT; do
    if lsof -i :$port >/dev/null 2>&1; then
        echo "❌ 端口 $port 被占用"
        echo "   可能原因："
        echo "   1. 项目已启动，访问 http://localhost:$FRONTEND_PORT"
        echo "   2. 其他程序占用，请手动释放"
        echo "   3. 上次未正常停止，运行: ./run.sh stop"
        exit 1
    fi
done
```

**如果确实需要多实例**：使用环境变量明确指定
```bash
INSTANCE=2 ./run.sh start  # 使用 8002/3002
```

### 参考配置
前端 `vite.config.ts`：
```typescript
export default defineConfig({
  server: {
    port: 3001,
    strictPort: true,  // 端口占用时直接失败，不自动漂移
    proxy: {
      '/api': {
        target: `http://localhost:${process.env.BACKEND_PORT || 8000}`,
        changeOrigin: true,
      }
    }
  }
})
```

---

## 三、问题 3：启动状态不可见

### 实际现象
- 脚本后台运行，用户不知道成功了还是失败了
- 需要手动 `curl http://localhost:8000/health` 检查
- 启动失败时日志分散在 `logs/` 目录，不易查找

### 建议方案
**启动后自动健康检查 + 结果展示**：
```bash
start() {
    # ... 启动服务 ...
    
    # 等待服务就绪
    echo "等待服务启动..."
    for i in {1..30}; do
        if curl -s http://localhost:$BACKEND_PORT/health >/dev/null 2>&1; then
            echo "✅ 后端启动成功"
            break
        fi
        sleep 0.5
    done
    
    # 显示访问信息
    echo ""
    echo "========================================"
    echo "服务已启动"
    echo "========================================"
    echo "前端: http://localhost:$FRONTEND_PORT"
    echo "后端: http://localhost:$BACKEND_PORT"
    echo "文档: http://localhost:$BACKEND_PORT/docs"
    echo ""
    echo "查看日志: ./run.sh logs"
    echo "停止服务: ./run.sh stop"
    echo "========================================"
}
```

**启动失败时自动显示错误**：
```bash
start() {
    # ... 启动 ...
    
    if ! curl -s http://localhost:$BACKEND_PORT/health >/dev/null 2>&1; then
        echo "❌ 后端启动失败"
        echo ""
        echo "最后 10 行日志:"
        tail -10 logs/backend.log
        echo ""
        echo "完整日志: logs/backend.log"
        exit 1
    fi
}
```

---

## 四、问题 4：开发模式切换不直观

### 实际现象
- 开发模式通过 `SKIP_AUTH=true` 环境变量控制
- 用户不知道当前是不是开发模式
- 需要看脚本输出或检查环境变量

### 建议方案
**显式的开发模式标识**：

1. **启动时明确显示**：
```bash
if [ "$MODE" = "dev" ]; then
    export SKIP_AUTH=true
    echo "🛠️  开发模式（认证已跳过）"
else
    echo "🔒 正常模式（需要登录）"
fi
```

2. **前端标题栏标识**：
```typescript
// App.tsx 或 Layout.tsx
const isDev = import.meta.env.DEV || import.meta.env.VITE_SKIP_AUTH === 'true';

// 浏览器标签页标题
document.title = isDev ? '[DEV] CRM 系统' : 'CRM 系统';

// 页面右上角标识
{isDev && <Tag color="orange">开发模式</Tag>}
```

3. **后端 API 标识**：
```python
@app.get("/health")
async def health():
    return {
        "status": "healthy",
        "mode": "development" if settings.SKIP_AUTH else "production",
        "auth": "disabled" if settings.SKIP_AUTH else "enabled"
    }
```

---

## 五、问题 5：首次启动门槛高

### 实际现象
新成员加入或新环境部署时：
1. 手动安装 Python 依赖
2. 手动安装 Node 依赖
3. 手动启动 docker-compose
4. 手动运行建表脚本
5. 手动运行种子数据脚本
6. 检查配置

### 建议方案
**一键初始化命令**：
```bash
./run.sh init
```

**实现逻辑**：
```bash
init() {
    echo "🚀 初始化项目..."
    
    # 1. 检查依赖
    command -v python3 >/dev/null || { echo "❌ 需要 Python 3"; exit 1; }
    command -v node >/dev/null || { echo "❌ 需要 Node.js"; exit 1; }
    command -v docker >/dev/null || { echo "⚠️  建议安装 Docker"; }
    
    # 2. 安装依赖
    echo "安装后端依赖..."
    cd backend
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    cd ..
    
    echo "安装前端依赖..."
    cd frontend && npm install && cd ..
    
    # 3. 启动基础设施
    if command -v docker >/dev/null; then
        echo "启动 PostgreSQL 和 Redis..."
        docker-compose up -d
        sleep 3
    fi
    
    # 4. 数据库准备
    echo "创建数据表..."
    cd backend && python scripts/create_tables.py && cd ..
    
    # 5. 种子数据
    echo "导入种子数据..."
    cd backend && python scripts/seed_complete.py && cd ..
    
    echo ""
    echo "✅ 初始化完成！"
    echo "启动项目: ./run.sh start"
}
```

---

## 六、建议的目录结构

基于以上改进，建议的脚本组织结构：

```
project-root/
├── run.sh                 # 统一入口（用户唯一需要记的）
├── scripts/
│   ├── lib/
│   │   ├── colors.sh      # 颜色输出
│   │   ├── ports.sh       # 端口管理
│   │   └── process.sh     # 进程管理
│   ├── init.sh            # 初始化
│   ├── start-backend.sh   # 后端启动
│   ├── start-frontend.sh  # 前端启动
│   └── diagnose.sh        # 诊断
├── .run/                  # 运行时文件（gitignore）
│   ├── pids              # PID 记录
│   └── config            # 当前使用的端口
├── logs/                  # 日志（gitignore）
└── .env.example          # 环境变量模板
```

---

## 七、经验总结

### 应该做的 ✅
1. **单一入口**：一个 `run.sh` 处理所有操作
2. **固定端口**：确定性优于便利性
3. **PID 文件**：记录启动信息，便于停止
4. **自动清理**：启动前清理残留，停止后清理 PID
5. **状态可见**：启动成功/失败都明确告知用户
6. **开发标识**：让用户清楚知道当前模式

### 避免做的 ❌
1. **自动端口漂移**：会导致配置混乱
2. **多个入口脚本**：用户会困惑
3. **静默失败**：后台启动失败用户不知道
4. **硬编码配置**：应该可配置但要有默认值
5. **忽略清理**：残留进程会导致端口冲突

---

## 八、参考实现

本项目可参考的实现：

| 文件 | 说明 |
|------|------|
| `start_all.sh` | 当前的启动脚本（含端口查找、dev 模式） |
| `stop_all.sh` | 当前的停止脚本（含 PID 文件、端口扫描） |
| `PROJECT_IMPROVEMENTS.md` | 本文件 |

其他项目可参考的技术：
- Docker Compose：标准化环境
- Make：简单的命令聚合
- PM2：Node.js 进程管理
- Supervisor：系统级进程管理

---

*本文档记录本项目的实际问题，但建议具有通用性，可供类似技术栈项目参考。*
*技术栈：Python FastAPI + React + PostgreSQL + Docker*
