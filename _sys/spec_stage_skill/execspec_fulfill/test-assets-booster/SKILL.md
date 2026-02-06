---
name: test-assets-booster
description: 当基准测试策略已确定但测试资产偏薄时使用，补出 unit/integration/e2e 缺口 backlog。
---

# Test Assets Booster（测试资产增强）

> **Scope**: ExecSpec 执行阶段 · Fulfill ExecSpec  
> **目标**: 保持测试资产持续增长、符合 AICTXT 目标比例，避免多 Agent 随意发挥导致测试层次失衡。

---

## 1. 适用场景
- 启动新的 SubPlan / Round，担心测试覆盖不足或层次不平衡。
- Dashboard 或 AICTXT 标记 `STACK_UNCLEAR` / `COVERAGE_GAP` / `TEST_DEBT`。
- 多 Agent 并发执行，需要一个统一的“测试资产补强” backlog。
- 用户要求复盘测试资产（Unit/Integration/E2E）分布情况。

---

## 2. 输入
- `_exec_specs/_current/master/ExecSpecMasterPlan.md`、`ExecSpecMasterDashboard.md`（含 Progress Snapshot）。
- `_exec_specs/_current/_subplans_*`（关注 Round 的 Test Steps、Evidence slot）。
- `spec/verification/aictxt*.md`（读取 `Verification Organization`、`Verification Mapping`、Toolchain Guardrails）。
- `spec/verification/*/sc.md`、`goal.md`（确认场景与验收标准）。
- 现有测试目录 / 覆盖报告（如 `tests/unit`, `tests/integration`, `tests/e2e`, coverage summary）。
- `SPEC_PRJ_ENTRYPOINTS`（判断应用类型组合）。

---

## 3. 输出
- `ExecSpec_TestAssets_Boost_Report.md`（建议保存到 `_reports/` 或 `_temp/`）：
  - 当前 Unit / Integration / E2E 资产清单与数量
  - 针对每个 GOAL / SC / SubPlan 的缺口分析
  - 建议新增的测试任务（包含层级、所属 Round、优先级、Owner）
- Dashboard `Progress Snapshot` 更新：`Tests Added / Debt Burn` 填写新增动作、下一步。
- 可选：在 `_exec_specs/_current/master/ExecSpecMasterDashboard.md` 的 `📊 Test Assets` 区块追加行。

---

## 4. 应用类型 → 参考比例
| 应用类型（来自 `SPEC_PRJ_ENTRYPOINTS`） | 推荐比例 | 额外强调 |
|-----------------------------------------|----------|----------|
| `WEB_APP` / SPA / 移动端               | Unit 50% / Integration 20% / E2E 30% | UI状态、可访问性、跨浏览器/设备 |
| `API` / 微服务                          | Unit 60% / Integration 30% / E2E 10% | Contract / 序列化一致性 / Load |
| `JOB` / `SERVICE` / `CLI`               | Unit 55% / Integration 35% / E2E 10% | 调度、重试、幂等性、日志回放 |
| `LIB` / SDK                             | Unit 70% / Integration 20% / E2E 10% | API 兼容性、SemVer、跨平台运行 |
| `MIXED`（Web + API + Job 等）          | 按入口分别计算，再加 Cross-layer Tests | DTO 校验、消息格式、升级路径 |

> 📝 实际比例需参考 AICTXT `Testing & Quality Toolchain` 或 `Verification Mapping` 中声明的门禁；本表仅作基线。  
> ⚠️ **命名映射**：部分前端项目把“服务层测试/主进程测试/页面测试”视为自身的 Unit/Integration/E2E。运行本 Skill 前请阅读项目文档（AICTXT 或 README）确认命名映射，例如：  
> - Service-layer test ≈ Unit（纯函数/Store/Hook）  
> - Main process test ≈ Integration（API 调用 + 状态管理）  
> - Page test / Playwright suite ≈ E2E（完整页面 + 路由 + 后端 mock）  
> 若项目采用自定义层级，先在报告中写出“映射关系”，再套用比例。

---

## 5. 执行步骤
1. **读取基线**  
   - AICTXT `Verification Mapping` 中的维度 → Primary Verification → Evidence。  
   - `Toolchain Guardrails`（若存在）了解必须使用的框架/命令。  
   - `SPEC_PRJ_ENTRYPOINTS` 与 SubPlan 类型，确定适用比例。

2. **盘点现有资产**  
   - 扫描测试目录（可按约定：`tests/unit`, `tests/integration`, `tests/e2e`，或从 `package.json` / `pyproject.toml` / `go test` marker 判断）。  
   - 结合 CI / coverage 报告（如 `coverage-summary.json`、`lcov.info`）。  
   - 若前端测试以“Service/Main/Pages”命名，按映射表统计数量；必要时读取 `package.json` 脚本或 `playwright.config` 等文件确认实际可运行的 suite。
   - 将测试文件映射回 GOAL / SC（参考测试文件头的 `GOAL:` `SC:` 注释，或 ExecSpec Round 记录）。

3. **对比比例与缺口**  
   - 计算每类测试数量 / 权重；与推荐比例或 AICTXT 要求比较。  
   - 如果存在“某层无测试”情况（例如前端没有 Page/E2E suite），明确写出“目前无可运行套件，需补充”——避免默认假设可以运行。  
   - 对每个 GOAL / SC 标记 `✅ 满足` / `⚠️ 欠缺` / `❌ 缺失`。  
   - 注意非功能类门禁（安全、性能、可观测）是否落地。

4. **生成补强计划**  
   - 为不足的层级生成 backlog：包含 `Test Layer`、`Target GOAL/SC`、`Scenario`、`建议工具`、`Owner/SubPlan`。  
   - 建议 Round 的执行顺序：先 Unit → Integration → E2E / Contract / Smoke。  
   - 对多 Agent 场景，指明“可并行”与“须串行”的测试任务，避免互相覆盖。  
   - 若需新增测试工具或框架，检查与 `Toolchain Guardrails` 是否冲突；若冲突，提示 HITL。

5. **写回 / 留痕**  
   - 输出 Boost Report（附表格 + 建议 + 风险）。  
   - 在 Dashboard `Progress Snapshot` 中记录“新增/计划中的测试任务”与下一步。  
   - 如更新 SubPlan，请遵守 ExecSpec 模板：在对应 Round 的 `Plan/Do` 段补充测试动作。

---

## 6. 注意事项
- **SSOT**：任何测试工具或命令变更必须与 AICTXT / Toolchain Guardrails 对齐；若需新增，先更新 DESIGN 基线或记录 HITL。  
- **多 Agent 并发**：为每个补强任务指定 Owner 或 SubPlan，避免两个 Agent 同时改同一测试套件。  
- **可执行证据**：每次新增测试后，要求 `Evidence`（Git commit / CI build /截图），并在 Dashboard log 中引用。  
- **和其他 Skill 协作**：  
  - 需要节奏 → 调用 `tdd-red-green-refactor`。  
  - 需要代码质量 → `code-quality-gate` / `pr-code-review`。  
  - 需要 SSOT 检查 → `execspec-dashboard-ssot-guard`。

---

## 7. 验收标准
- 已生成 Boost Report 并写入 `_reports/`（或 `_temp/` 草稿）。  
- Dashboard `Progress Snapshot` 更新了“Tests Added / Next”。  
- Backlog 中的测试任务写明层级、范围、Owner，并与 GOAL / SC / SubPlan 对应。  
- 若存在缺口，记录 `📌 TEST_DEBT` 并附整改计划；完成后取消标记。
