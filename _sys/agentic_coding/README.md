# spec/ → ExecSpec 工作包 → code 转换工具使用指南（AGENTIC SPEC FORGE）

将 `spec/` 工作包编译为 ExecSpec 工作包，并用于后续按 SubPlan 落实代码与测试的工具集。

> ⚠️ 工具可用性：流程不做元数据分叉；详尽度完全由 `spec/` 与约束/宪章决定。若 spec 提供更深门禁或字段，必须在 ExecSpec/SubPlan 中显式落盘，禁止降级或省略。  
> ✅ 总原则：ExecSpec（Session 3/4）只消化 spec/constraints/AICTXT 的真实内容，不基于元数据做分叉或裁剪。

## 🎯 核心价值：spec/ → ExecSpec 工作包 → code

### 🎯 Session 3 vs Session 4 边界（关键区分）

**Session 3: 编译执行规范（Compile ExecSpec）**
- **输入**: `spec/` 目录的三阶段文档（REQUIREMENTS/DESIGN/VERIFICATION）
- **输出**: `_exec_specs/_current/` 目录的可执行工作包（master + _subplans_* + Dashboard）
- **职责**: 把 Stage 3 的验收口径"编译"为 Session 4 的任务清单
- **边界**: 只产出规划文档，不产出代码

**Session 4: 落实执行规范（Fulfill ExecSpec）**
- **输入**: `_exec_specs/_current/_subplans_non_slice/ExecSpecSubPlan_*.md` + `_exec_specs/_current/_subplans_slices/<slice_id>/exec_spec_sub_plan.md`（同目录含 `exec_evidence.md`）
- **输出**: 代码实现 + 测试用例 + 运行证据
- **职责**: 按 SubPlan 的 GOAL/Strategy/Acceptance 执行 TDD 循环（Red → Green → Refactor）
- **边界**: 按验收标准落地，通过门禁即完成

**关键原则**: Session 3 固化"什么算成功"，Session 4 按口径推导"如何实现"。

**交接清单**:

| 维度 | Session 3 产出 | Session 4 入口 |
|------|---------------|---------------|
| **产物文件** | `ExecSpecMasterPlan.md`<br/>`ExecSpecMasterDashboard.md`<br/>`ExecSpecMasterConstraints.md`<br/>`ExecSpecSubPlan_*.md`（non-slice）<br/>`exec_spec_sub_plan.md`（slice） | SubPlan 的 `## SubPlan 启动协议（Session 4）`<br/>Dashboard 的 `## Progress Snapshot` |
| **状态管理** | Dashboard 初始化（编译完成态） | Dashboard 追加（执行期实时更新） |
| **证据形态** | 编译期 Evidence（Post-Build Gate） | 执行期 Evidence（commit/PR/Evidence ID） |
| **Next 动作** | `Proceed: <First SubPlan> (Round 1)` | 按 SubPlan 完结协议推进 |

> 📖 详见 `TDD_FIRST_PHILOSOPHY_ENHANCEMENT_MASTER_PLAN.md § 2.2`

---

借鉴 AGENTIC SPEC FORGE（ASF）体系核心理念：

```mermaid
graph LR
	    A[spec/工作包<br/>项目文档] -->|编译| B[ExecSpec<br/>work package]
	    B -->|AI执行| C[项目代码<br/>code/test]
    
    style A fill:#fff4e1
    style B fill:#ffe1f5  
    style C fill:#e1ffe1
```

**这里的工具专门解决第2步**：将已有的脚手架文档（`spec/`）分解并编译为 AI 可执行的 ExecSpec 工作包。

### 转化价值
- **从静态文档** → **可执行规范（ExecSpec）**
- **从需求描述** → **具体任务序列** 
- **从设计思路** → **编码步骤**
- **从验收标准** → **测试清单**

## 🚀 快速开始

### Part A: 编译执行规范（Session 3）

### 黑白无常机制（Session 3 的默认质量闭环）

- **黑无常=Build（Builder）**：按 `Build_Exec_Spec_Plans.md` 编译产出 `_exec_specs/_current/`（master + _subplans_* + Dashboard + work_items）。
- **白无常=Inspect（Inspector）**：编译完成后立即复检与最小修补（Post-Compile Gate），并把结果写回 Dashboard `Progress Snapshot`（证据 + 唯一 Next）。
- **执行前兜底**：Session 4 Start/Resume 前再跑一次 Preflight（轻量门禁），防止断点续跑带缺口开跑。

**一句话启动**：
```
我有 `spec/` 工作包，要编译为 ExecSpec 工作包（执行规范）。

按 `spec/spec_variables.md` 的路径锚点字段与约束/AICTXT 信息启动 ExecSpec 编译工作流（忽略元数据分叉，尤其是等级差异）。

SPEC位置：[上传spec文件夹]
转换工具：[上传Build_Exec_Spec_Plans.md]

从头开始执行。
```

**质量口径来源**：
- `spec/spec_variables.md`（项目元信息；仅作路径锚点）
- `spec/verification` 与 `_sys/spec_stage_constraints/CONSTRAINT_*`（门禁与验收口径）
- `spec/verification` 的 AICTXT（测试环境与运行策略）

**期望输出**：生成 ExecSpec 工作包（master + _subplans_* + Dashboard + work_items）
```mermaid
graph LR
	    A[输入：spec/工作包] --> B[输出：ExecSpec 文档集]
	    B --> C[Constraints<br/>目录规范]
	    B --> D[MasterPlan<br/>总控蓝图]
	    B --> E[SubPlan×N<br/>详细执行单元]
	    B --> F[Dashboard<br/>进度监控]
```

> 说明：本体系的“权威件套”以 `_exec_specs/_current/` 为准（master + _subplans_* + work_items + Dashboard）。经验记录可写入 Dashboard 或另行归档，但不作为权威必需件套的一部分。

---

### Part B: 落实执行规范（Session 4）

**新session启动**：
```
按 SubPlan（non-slice）或 slice `exec_spec_sub_plan` 的 Round 1 执行：
- 实现对应代码与测试
- 运行测试验证
- 检查覆盖率/门禁达标（以 spec/constraints/AICTXT 为准）
- 更新进度到Dashboard
```

> ✅ 建议默认路径：Session 3 编译完成后先进行一次 Post-Compile 复检（白无常 Gate；黑白无常机制：黑无常=Build，白无常=Inspect），Session 4 Start/Resume 前再做一次 Preflight 兜底门禁；两者都以 `_exec_specs/_current/` 与 `_sys/agentic_coding/principles/ExecSpec_Principles_*.md` 为权威口径（跨平台、工具无关）。

**执行节奏**：
```mermaid
flowchart LR
    A[读取SubPlan] --> B[执行Round]
    B --> C[生成代码+测试]
    C --> D[验收检查]
    D --> E[继续下一Round]
```

**人机协作要点**：
- ✅ **用户把关质量** - 按验收标准检查代码
- ✅ **AI负责生成** - 根据Plan自动编写代码和测试
- ✅ **循环迭代** - 一个Round完成后继续下一个

---

## 📋 详细说明

### 转化工作流程

```mermaid
flowchart TD
    A[spec/工作包] --> B[读取 spec/variables + 约束口径]
    B --> C[启动 ExecSpec 编译工作流]
	    C --> D[生成 ExecSpec 工作包]
	    D --> E[新session执行代码]
```

### 准备材料
- **`spec/`工作包** (包含3阶段文档: 需求→设计→验证)
- **转换引擎文件**：
- `Build_Exec_Spec_Plans.md`（编译引擎；结构不分级，详尽度由 spec 决定）

### Post-Compile 复检（默认必做）
- 复检入口（白无常）：`Inspect_ExecSpec_Post_Build.md`（Post-Compile 全量 Gate + Session 4 Preflight）
- 触发方式：Build 结束后自动执行，不需要用户“继续”
- 口径权威（SSOT）：`_sys/agentic_coding/principles/ExecSpec_Principles_Index.md`（导航）与 `_sys/agentic_coding/principles/ExecSpec_Principles_*.md`（规则本体）

### ExecSpec 文件生成位置
- **ExecSpec 输出目录**：`_exec_specs/_current/`
- 所有 ExecSpec 工作包文件（master + _subplans_* + work_items + Dashboard）将写入 `{SPEC_PRJ_ROOT_DIR}/_exec_specs/_current/` 目录
- 编译流程会创建或检查该目录是否存在

## ⚠️ 执行要点

### 标准配合流程
1. **AI 自动执行** → Step 0-14 全流程 + Post-Compile Inspect
2. **用户仅在 HITL/授权/硬阻塞时回应** → 其余阶段不需要“继续”
3. **完成口径** → Build 完成后触发 Inspect；Inspect PASS 后才宣告“全部完成”

### 关键注意事项
- ✅ 默认不需要输入“继续”，除非触发 HITL/授权/硬阻塞
- ✅ 仅在“授权型动作/硬阻塞”时才需要 HITL；默认 Auto-first（不反复二选一打断）
- ✅ 中途不要修改核心需求
- ❌ 不要跳步或要求并行执行

### HITL决策模板
- **文件冲突**："A.备份覆盖" / "B.保留现有" / "C.暂停Review"
- **技术栈确认**："确认" / "改为XXX" / "解释选择原因"
- **质量标准**："同意" / "提高到XX%" / "放宽到XX%"

## ✅ 验收成果

转换完成后至少应存在以下权威文件/目录（以 `_exec_specs/_current/` 为准）：

- `master/ExecSpecMasterConstraints.md`
- `master/ExecSpecMasterPlan.md`
- `master/ExecSpecMasterDashboard.md`
- `_subplans_non_slice/ExecSpecSubPlan_*.md`
- `_subplans_slices/<slice_id>/exec_spec_sub_plan.md` + `exec_evidence.md`
- `_iteration_control/work_items.md`
- `README.md`

> 说明：`Lessons/经验记录` 允许写入 Dashboard 或另行归档，但不作为权威必需件套的一部分。

## 🔄 代码生成执行

### Round执行循环
```mermaid
graph TD
    A[用户：按SubPlan执行Round] --> B[AI：生成代码+测试]
    B --> C[用户：验收检查]
    C --> D{质量达标?}
    D -->|是| E[继续下一Round]
    D -->|否| F[指出问题要求修复]
    F --> B
    E --> G[重复循环直至完成]
```

## 💡 常见问题

| 问题 | 解决方案 |
|------|----------|
| 卡在某步骤 | 检查SPEC完整性 → 缩小范围/简化需求 → 补齐约束与AICTXT |
| Plan质量不满意 | 重新开始 → 提供更详细SPEC → 在HITL点明确要求 |
| 中途修改需求 | 尽量在Step 1-4修改 → 评估影响 → 必要时重启 |

## 🎯 核心价值

**工具价值**：文档 → ExecSpec 工作包 → 代码的标准化转换链路  
**用户价值**：业务判断、质量把关、风险控制、创新思考
