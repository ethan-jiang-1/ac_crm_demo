# CRM 项目改进建议记录

> 记录项目实际运行中发现的问题和改进建议，供后续迭代参考。

## 一、启动/停止体验问题（高优先级）

### 1.1 入口脚本混乱
**现状**：
- `start_all.sh` - 正常启动
- `start_all.sh --dev` - 开发模式
- `start_dev.sh` - 快捷方式
- `stop_all.sh` - 停止服务

**问题**：
- 脚本太多，用户不知道用哪个
- 停止脚本和启动脚本没有配对关系（start_dev.sh 启动的，stop_all.sh 不一定能正确识别）
- 没有统一的入口管理

**建议**：
- 统一为单个入口脚本，通过子命令区分：
  ```bash
  ./crm.sh start      # 正常启动
  ./crm.sh start:dev  # 开发模式
  ./crm.sh stop       # 停止服务
  ./crm.sh restart    # 重启
  ./crm.sh status     # 查看状态
  ./crm.sh logs       # 查看日志
  ```

### 1.2 端口漂移问题
**现状**：
- 脚本会自动寻找空闲端口（8000-8100, 3000-3100）
- 每次启动端口可能不同
- 用户不知道实际用的是哪个端口

**问题**：
- 浏览器书签失效
- API 测试地址不固定
- 前后端端口不配对（后端变了，前端 proxy 没同步）

**建议**：
- **方案A**：固定端口，如果被占用就报错提示用户手动停止
- **方案B**：使用 `.env` 文件记录上次使用的端口，保持一致
- **方案C**：使用 docker-compose，内部网络固定，外部映射随机

### 1.3 启动状态不可见
**现状**：
- 后台启动，用户不知道成功了还是失败了
- 需要手动检查端口或日志

**建议**：
- 启动脚本增加 `--foreground` 模式，实时显示输出
- 或者启动完成后自动打开浏览器
- 启动失败时自动显示错误日志最后几行

### 1.4 停止不彻底
**现状**：
- 有时端口仍被占用
- 需要手动 kill 进程

**建议**：
- 停止脚本增加强制模式 `./crm.sh stop --force`
- 启动前自动清理残留进程

---

## 二、Entry Run 缺失（高优先级）

### 2.1 现状
- 有 `requirements.txt` 和 `package.json`（Build Entry）
- 但没有统一的 Run Entry

### 2.2 建议
创建一个统一的运行入口：

```bash
#!/bin/bash
# crm.sh - 统一入口

set -e

COMMAND=${1:-help}
shift || true

case $COMMAND in
  start)
    mode=${1:-normal}
    if [ "$mode" = "dev" ]; then
      export SKIP_AUTH=true
    fi
    docker-compose up -d db redis
    ./scripts/wait-for-db.sh
    ./scripts/start-backend.sh --port 8000
    ./scripts/start-frontend.sh --port 3001
    ;;
  
  stop)
    ./scripts/stop-all.sh
    ;;
  
  status)
    ./scripts/check-status.sh
    ;;
  
  logs)
    service=${1:-all}
    tail -f logs/${service}.log
    ;;
  
  doctor)
    ./scripts/diagnose.sh
    ;;
  
  *)
    echo "Usage: ./crm.sh {start|stop|status|logs|doctor}"
    ;;
esac
```

---

## 三、用户体验问题（中优先级）

### 3.1 首次启动门槛高
**现状**：
- 需要手动安装 Python 依赖
- 需要手动安装 Node 依赖
- 需要手动启动 docker-compose
- 需要手动运行种子数据脚本

**建议**：
- 一键初始化脚本：
  ```bash
  ./crm.sh init  # 安装所有依赖、建表、导入种子数据
  ```

### 3.2 开发模式识别困难
**现状**：
- 启动后不知道当前是 dev 模式还是 normal 模式
- 前端页面没有 dev 标识

**建议**：
- 前端标题栏显示 [DEV] 标识
- 后端 API 返回当前模式信息
- 日志中明确标注模式

### 3.3 错误提示不友好
**现状**：
- 401 错误时用户不知道需要登录
- 数据库连接失败时错误信息难以理解

**建议**：
- 前端拦截 401，自动跳转到登录页
- 启动脚本检查数据库连接，给出明确的修复指引

---

## 四、技术架构问题（中优先级）

### 4.1 端口管理混乱
**现状**：
- 硬编码端口 8000/3001
- 自动漂移导致前后端不匹配

**建议**：
- 使用环境变量管理端口
- `.env` 文件记录实际使用的端口
- 前端动态读取后端地址

### 4.2 进程管理脆弱
**现状**：
- 依赖 PID 文件
- PID 文件可能丢失或过期

**建议**：
- 使用进程名 + 端口双重验证
- 或者使用 supervisor/pm2 等进程管理工具

### 4.3 日志分散
**现状**：
- 多个日志文件在 logs/ 目录
- 需要手动查看不同文件

**建议**：
- 统一日志格式
- 提供 `./crm.sh logs` 命令聚合查看
- 或者使用 docker-compose logs 统一输出

---

## 五、文档问题（低优先级）

### 5.1 文档分散
**现状**：
- README.md
- CLAUDE.md
- backend/CLAUDE.md
- frontend/CLAUDE.md

**建议**：
- 合并为一个文档，或者明确分工：
  - README.md - 用户入门
  - CONTRIBUTING.md - 开发者指南
  - docs/ - 详细文档

### 5.2 缺少故障排查指南
**建议**：
- 增加 TROUBLESHOOTING.md
- 常见错误和解决方案

---

## 六、Skill 沉淀建议

### 6.1 可复用的 Skill 组件

#### Skill 1: Python + React 项目启动管理
```
skills/project-launcher/
├── SKILL.md
├── templates/
│   ├── launcher.sh          # 统一入口脚本
│   ├── start-backend.sh     # 后端启动模板
│   ├── start-frontend.sh    # 前端启动模板
│   └── docker-compose.yml   # 基础设施
└── examples/
    └── crm/                 # 本项目作为示例
```

#### Skill 2: 端口管理最佳实践
```
skills/port-manager/
├── SKILL.md
├── scripts/
│   ├── find-free-port.sh
│   ├── reserve-port.sh      # 预留端口到 .env
│   └── release-port.sh
└── examples/
```

#### Skill 3: 开发模式切换
```
skills/dev-mode-toggle/
├── SKILL.md
├── templates/
│   ├── auth-middleware.py   # 支持 SKIP_AUTH
│   ├── dev-user.ts          # 前端 dev 用户
│   └── env-config.sh
└── examples/
```

### 6.2 Skill 设计原则

1. **单一职责**：每个 skill 解决一个具体问题
2. **可配置**：通过环境变量或配置文件定制
3. **示例驱动**：提供完整的可运行示例
4. **文档完整**：SKILL.md 包含使用场景、安装、配置、示例

---

## 七、待办清单

### 立即做（本周）
- [ ] 创建统一的 `crm.sh` 入口脚本
- [ ] 固定端口，移除自动漂移逻辑
- [ ] 创建 TROUBLESHOOTING.md

### 短期做（本月）
- [ ] 沉淀 `project-launcher` skill
- [ ] 增加 `./crm.sh init` 一键初始化
- [ ] 改进错误提示和诊断

### 长期做（下季度）
- [ ] 考虑使用 docker-compose 作为默认启动方式
- [ ] 集成进程管理工具（pm2/supervisor）
- [ ] 完善文档体系

---

## 八、参考链接

- 当前启动脚本：`start_all.sh`, `start_dev.sh`, `stop_all.sh`
- 诊断脚本：`backend/scripts/diagnose_system.py`
- 相关文档：`README.md`, `CLAUDE.md`

---

*记录时间：2026-02-07*
*记录人：AI Assistant*
*下次回顾：下次迭代规划时*
