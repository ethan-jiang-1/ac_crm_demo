# 全栈项目启动体验改进指南

> 针对 Python/FastAPI + React/Node.js 全栈项目的启动、停止、开发体验改进建议。
> 适用于类似技术栈的项目，可作为新项目脚手架的参考。

---

## 一、统一入口设计（Entry Point Design）

### 1.1 问题描述
- 脚本碎片化：`start.sh`, `dev.sh`, `run-backend.sh`, `run-frontend.sh` 等
- 用户不知道用哪个脚本启动
- 启动和停止脚本不配对（A 启动的，B 不一定能正确停止）

### 1.2 建议方案
**单一入口原则**：
```bash
./project.sh {command} [options]
```

**推荐命令设计**：
| 命令 | 说明 |
|------|------|
| `start` | 正常启动（生产/演示模式） |
| `start:dev` 或 `dev` | 开发模式（热重载、跳过认证等） |
| `stop` | 停止所有服务 |
| `restart` | 重启服务 |
| `status` | 查看服务运行状态 |
| `logs [service]` | 查看日志（全部或指定服务） |
| `doctor` | 运行诊断检查 |
| `init` | 一键初始化（安装依赖、建表、种子数据） |

### 1.3 实现要点
- 使用 `.pids` 文件记录进程 ID
- 停止时优先使用 PID 文件，回退到端口扫描
- 命令行输出使用颜色区分（成功/警告/错误）

---

## 二、端口管理策略（Port Management）

### 2.1 方案对比

| 方案 | 优点 | 缺点 | 推荐场景 |
|------|------|------|---------|
| **A. 固定端口** | 简单、书签可用、前后端配置固定 | 冲突时直接失败 | 本地开发、小型团队 |
| **B. 自动漂移** | 永不冲突 | 端口不固定、配置复杂 | 不推荐 |
| **C. 环境变量** | 可配置、CI/CD 友好 | 需要额外配置 | 多人协作、CI 环境 |
| **D. Docker 内部网络** | 完全隔离、端口无冲突 | 需要 Docker | 标准化环境 |

### 2.2 推荐方案：固定端口 + 冲突检测
```bash
# 默认端口
BACKEND_PORT=8000
FRONTEND_PORT=3000

# 启动前检查
if lsof -i :$BACKEND_PORT >/dev/null 2>&1; then
    echo "Error: Port $BACKEND_PORT is already in use"
    echo "Run: ./project.sh stop"
    exit 1
fi
```

### 2.3 前后端端口同步
- 前端代理配置应从环境变量读取后端端口
- 或使用固定的端口对（如 8000/3000, 8001/3001）

---

## 三、进程生命周期管理（Process Lifecycle）

### 3.1 优雅停止（Graceful Shutdown）
```bash
graceful_stop() {
    local pid=$1
    local name=$2
    
    # 1. 发送 SIGTERM
    kill $pid 2>/dev/null
    
    # 2. 等待最多 3 秒
    for i in {1..30}; do
        if ! kill -0 $pid 2>/dev/null; then
            echo "$name stopped gracefully"
            return 0
        fi
        sleep 0.1
    done
    
    # 3. 超时后强制结束
    kill -9 $pid 2>/dev/null
    echo "$name force-killed"
}
```

### 3.2 残留进程清理
启动前自动清理可能存在的残留进程：
```bash
cleanup_residual() {
    # 按端口查找并结束
    for port in $BACKEND_PORT $FRONTEND_PORT; do
        local pid=$(lsof -t -i :$port 2>/dev/null)
        if [ -n "$pid" ]; then
            echo "Cleaning up residual process on port $port (PID: $pid)"
            kill -9 $pid 2>/dev/null || true
        fi
    done
}
```

### 3.3 PID 文件可靠性
- PID 文件路径：`.pids` 或 `.run/pids`
- 格式：每行一个 `NAME=PID`
- 启动时如果 PID 文件存在，先检查进程是否还在运行
- 停止后删除 PID 文件

---

## 四、开发体验优化（Developer Experience）

### 4.1 开发模式标识
用户需要明确知道当前是开发模式还是生产模式：
- 前端标题栏添加 `[DEV]` 标识
- 后端 API 返回 `mode: "development"`
- 启动脚本输出中明确标注

### 4.2 一键初始化
新项目或新成员加入时，应能通过一个命令完成所有初始化：
```bash
./project.sh init
# 执行：
# 1. 安装 Python 依赖 (pip install -r requirements.txt)
# 2. 安装 Node 依赖 (npm install)
# 3. 启动基础设施 (docker-compose up -d db redis)
# 4. 等待服务就绪
# 5. 数据库迁移/建表
# 6. 导入种子数据
# 7. 显示访问地址
```

### 4.3 实时反馈
- **前台模式**：`./project.sh start --foreground` 实时显示输出
- **自动打开浏览器**：启动成功后自动打开前端页面
- **启动失败提示**：自动显示错误日志的最后 10 行

### 4.4 错误处理增强
- 数据库连接失败：给出具体的修复命令
- 端口被占用：提示如何释放端口
- 依赖缺失：提示安装命令

---

## 五、日志管理（Logging）

### 5.1 日志聚合
```bash
./project.sh logs           # 查看所有日志
./project.sh logs backend   # 仅查看后端
./project.sh logs frontend  # 仅查看前端
./project.sh logs -f        # 实时跟踪（follow）
```

### 5.2 日志目录结构
```
logs/
├── backend.log      # 后端控制台输出
├── frontend.log     # 前端控制台输出
├── access.log       # HTTP 访问日志（如有）
└── error.log        # 错误日志（如有）
```

### 5.3 日志轮转
生产环境应配置日志轮转，避免日志文件过大。

---

## 六、诊断工具（Diagnostics）

### 6.1 内置诊断命令
```bash
./project.sh doctor
```

**检查项**：
- 端口占用情况
- 依赖是否安装（Python, Node, Docker 等）
- 数据库连接状态
- 环境变量配置
- 磁盘空间

### 6.2 健康检查端点
后端应提供 `/health` 端点，返回：
```json
{
  "status": "healthy",
  "services": {
    "database": "connected",
    "redis": "connected"
  },
  "version": "1.0.0"
}
```

---

## 七、技术实现参考（Implementation Reference）

### 7.1 目录结构建议
```
project-root/
├── project.sh           # 统一入口（用户唯一需要记住的命令）
├── scripts/
│   ├── lib/
│   │   ├── colors.sh    # 颜色输出工具
│   │   ├── ports.sh     # 端口管理工具
│   │   └── process.sh   # 进程管理工具
│   ├── start-backend.sh
│   ├── start-frontend.sh
│   └── diagnose.sh
├── .run/                # 运行时文件（gitignore）
│   └── pids
├── logs/                # 日志目录（gitignore）
└── .env                 # 环境变量（gitignore）
```

### 7.2 环境变量管理
`.env` 文件：
```bash
# 开发配置
ENV=development
DEBUG=true
SKIP_AUTH=false

# 端口配置
BACKEND_PORT=8000
FRONTEND_PORT=3000

# 数据库
DATABASE_URL=postgresql://user:pass@localhost:5432/dbname
```

### 7.3 跨平台兼容
- macOS/Linux：使用 `lsof` 检查端口
- Windows：使用 `netstat -ano` 或 PowerShell
- 或使用 Python 脚本封装（跨平台）

---

## 八、渐进式采用建议（Adoption Guide）

### 阶段 1：基础（立即做）
- [ ] 创建统一的 `project.sh` 入口
- [ ] 实现 `start`, `stop`, `status` 三个基本命令
- [ ] 固定端口，冲突时友好提示

### 阶段 2：增强（本周）
- [ ] 实现 `logs` 命令
- [ ] 实现 `doctor` 诊断
- [ ] 添加开发模式标识

### 阶段 3：完善（本月）
- [ ] 实现 `init` 一键初始化
- [ ] 添加优雅停止
- [ ] 完善错误提示

### 阶段 4：进阶（下季度）
- [ ] Docker Compose 支持
- [ ] CI/CD 集成
- [ ] 多环境配置管理

---

## 九、相关 Skill 沉淀

这些改进建议可沉淀为以下可复用 Skill：

### Skill 1: project-launcher
统一的全栈项目启动管理方案。

### Skill 2: port-manager
端口分配、检测、管理的最佳实践。

### Skill 3: dev-mode-toggle
开发模式（跳过认证、模拟数据等）的实现模式。

### Skill 4: service-lifecycle
服务进程的生命周期管理（启动、停止、健康检查）。

---

## 十、总结

好的启动体验应该满足：

1. **单一入口**：用户只需要记住一个命令
2. **确定性**：固定端口、固定行为、可预期
3. **可见性**：状态一目了然，错误友好提示
4. **可恢复**：停止后干净，启动前自动清理
5. **可诊断**：出问题时有工具能快速定位

---

*本文档为通用改进建议，不绑定任何具体项目。*
*可根据实际项目技术栈（Python/Node/Go/Rust 等）调整实现细节。*
