---
name: tech-stack-baseline
description: 在需求刚明朗或准备定稿技术路线时使用，帮助把语言/框架/关键依赖/测试工具敲定，并写入 system_design_file 的唯一 SSOT 小节。
---

# Tech Stack Baseline Helper

## 1. 为什么需要它
- **脚手架阶段**：只拿到业务语义时，用本 SKILL 留下“候选 + 待澄清”列表，避免脚手架交付后空白。
- **设计/推敲阶段**：需要深入比较方案并固化唯一基线时使用本 SKILL。
- **多入口/多应用类型**：`SPEC_PRJ_ENTRYPOINTS` 可能包含 `WEB_APP`、`API`、`JOB`、`CLI`、`LIB`、`MIXED` 等组合，不同入口 → 不同技术需求。
- **并发执行**：编译/执行阶段多 Agent 需要唯一工具链 SSOT，否则会“各自挑包”导致冲突。

## 2. 触发信号与使用时机
| 触发信号 | 行为 |
|---------|------|
| 用户提到“想用 Python/Node/Go？用什么框架？” | 生成候选表 + 待确认问题，写入 system_design_file 草稿或 `_temp/tech_stack_discussion.md` |
| 需要确定技术细节（语言/框架/测试工具/依赖）以继续设计 | 对比方案、固化 baseline，写入 `## Tech Stack Baseline` |
| Registry/AICTXT/ExecSpec 出现 `STACK_UNCLEAR` | 回滚此 SKILL，补齐基线 |

触发优先级：
1. `SPEC_PRJ_ENTRYPOINTS` 不为空但 system_design_file 没有 `## Tech Stack Baseline`
2. 用户主动问“我们怎么选技术栈/框架/包/测试工具？”
3. ExecSpec/AICTXT 验收失败提示“缺少基线”

## 3. 输入
- `spec/design/[system_design_file].md`（若不存在则自动创建）
- `SPEC_PRJ_ENTRYPOINTS`、Registry 中设计/验证相关条目（看入口和已有技术信息）
- 相关 DESIGN/REQUIREMENTS/NFR 文档、`SPEC_PRJ_DESC`
- 用户临时补充的偏好、组织约束、现有资产（CI/CD、镜像、IDE 等）

## 4. 输出
- `[system_design_file]` 里的 `## Tech Stack Baseline` 小节 / 更新片段
- 可选 `_temp/tech_stack_discussion.md` 草稿，记录比较过程（仅供内部参考）

## 5. 应用类型 → 基线槽位
| App Type / Entry | 必填层 | 典型 guardrail 示例 |
|------------------|--------|---------------------|
| `WEB_APP` | 前端（React/Vue/Next/Remix）、UI组件、构建器（Vite/Webpack） | SSR vs CSR、状态管理、路由策略 |
| `API` | 语言/运行时、Web 框架（FastAPI/Express/Spring）、序列化库、OpenAPI 策略 | REST vs GraphQL、身份验证、速率限制 |
| `JOB`/`SERVICE` | 调度器/队列（Celery/Sidekiq/Temporal）、任务运行时、监控/重试机制 | Cron 表 vs 事件驱动、超时策略 |
| `CLI` | CLI 框架、参数解析库、日志与配置 | 包分发方式、跨平台依赖 |
| `LIB` | 语言版本、发布工具、兼容性策略、测试金字塔 | SemVer/ABI 兼容性、CI/CD 发布流程 |
| `MIXED` | WEB_APP + API + JOB/CLI 任意组合 | 针对每个入口分别写层，再列跨层依赖（共享 DTO、消息格式等） |

> 📌 组合规则：按照 `SPEC_PRJ_ENTRYPOINTS` 中列出的每种类型单独写层，再补一行“Cross-layer Dependencies”。不要试图写统一描述导致模糊。

## 6. 执行步骤（脚手架/设计阶段共用）
1. **收集信号**
   - 读取 `[system_design_file]` 现有内容、Registry 中 DES/VER 条目、`SPEC_PRJ_DESC`、NFR。
   - 获取 `SPEC_PRJ_ENTRYPOINTS`，识别多入口组合。
2. **澄清问题**
   - 语言偏好？团队已有技能？组织规定（如“必须用 JVM”）？
   - 部署/运行约束（Serverless/容器/裸机、多云/私有云、CI/CD 工具）？
   - 业务/合规/NFR 要求（实时性、吞吐、安全、可审计性）？
   - 脚手架阶段场景：若用户不知道选什么，列出 2-3 个问题帮助对方描述“熟悉/不熟悉/既定标准”。
3. **候选评估**
   - 每种入口写 1 个推荐方案 + ≤2 个备选（含优缺点：生态、性能、学习成本、兼容性、license、供应链）。
   - 结合应用类型共性（上表）和 NFR 给 Guardrail：例如“WEB_APP 必须支持 hydration/SSR”、“API 必须支持 OpenAPI 3.1 + JWT”、“JOB 要有失败重试 + 死信策略”。
   - 如果项目是移动端/IoT/微服务等，可引用 `special/mobile-app-thinking`、`special/web-app-thinking`、`special/microservice-thinking` 提供上游思路。
4. **落定唯一基线**
   - 语言 & 运行时版本（LTS / >= / <= + CPU/内存要求）。
   - 主框架/库（前端/后端/Job/CLI/Lib……）+ 版本范围/升级策略。
   - Critical Packages：数据库、缓存、消息队列、API 客户端、日志、监控、配置、i18n 等。
   - Testing & Quality Toolchain（unit、integration、E2E、契约测试、性能/安全工具、lint/formatter、coverage）。
   - Package Manager & Lockfile（npm/pnpm/yarn/pip/poetry/uv/go mod/cargo 等）+ 锁定策略（自动 vs 手动）。
   - Build / Run Command Contracts（`pnpm dev`、`make test`、`uv run api`、`turbo run lint` 等）。
   - Allowed substitution (HITL required)——留空写 `None`，或写“Go Fiber 3.x（需 HITL 批准 + 更新 Dashboard）”。
   - Assumptions / TBD——写“队列待定/Owner/截止时间”，方便后续跟踪。
5. **写入 system_design_file**
   ```markdown
   ## Tech Stack Baseline
   | Layer | Choice | Version / Range | Rationale |
   |-------|--------|-----------------|-----------|
   | Language | Python | 3.11.x (>=3.11.2) | 团队熟悉 + async 生态成熟 |
   | API Framework | FastAPI | 0.110.x | 与 Pydantic v2 兼容 |
   | DB & ORM | PostgreSQL + SQLAlchemy | 15.x / 2.0.x | 事务要求 + 生态 |
   ...
   ### Allowed substitution (HITL required)
   - Flask 3.x：仅当…（需 HITL 确认 + 更新 AICTXT/Dashboard）
   ### Assumptions / TBD
   - 消息队列：待编译 ExecSpec 前确认（Owner @ops，Issue #123）
   ```
6. **告知后续流程**
   - 编译 ExecSpec / AICTXT 只消费这份基线；任何未来改动 → 先更新本节 + 记录 HITL。
   - 若只是脚手架草稿，明确标 `ASSUMPTION_ONLY` 或 `TBD`，并在设计推敲阶段重新运行本 SKILL。

## 7. 注意事项 / Degrade 逻辑
- **泛化守则**：SKILL 提建议 + Guardrail + 评估角度，最终选择仍由用户/HITL 拍板。
- **多入口**：按入口分层，`MIXED` 项目要写“Cross-layer Dependencies”（例如“共享 DTO 使用 Protobuf 3.21.x”）。
- **关联 SKILL**：可推荐 `special/web-app-thinking`、`special/mobile-app-thinking`、`dev-tech-view-supplement` 等继续推敲；但 baseline 仍回写本小节。
- **缺资料时**：标 `TBD` 并说明“需用户回答以下问题”，同时 `📌 STACK_UNCLEAR` 写入 Dashboard。
- **追溯**：在小节末尾写“Last Update / Approver / HITL Needed”。

## 8. 验收标准
- `[system_design_file]` 包含结构化 `## Tech Stack Baseline` 小节，覆盖语言/框架/关键依赖/测试/包管理/命令。
- Allowed substitution 字段存在（无候选时写 `None`）。
- Assumptions/TBD 写出未决项及负责窗口。
- 对于多入口项目，表格按入口层拆开或列 Cross-layer 行。
- 用户/Owner 明确知晓“后续改动需先修改此节 + HITL”。
