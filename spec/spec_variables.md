# SPEC核心变量

> **文件定位**: `spec/` 元数据（Metadata）- 跨工作流运行上下文连续性的唯一变量与阶段状态记录（SSOT，非 Artifact）
> **更新边界**: 禁止自创变量；状态机只允许 `NOT_STARTED/INITIALIZED/REFINED/LOCKED`；入口类型只允许 `WEB_APP/API/JOB/CLI/LIB/MIXED/TBD`

## 核心变量 (5个+1个补充)

1. **SPEC_PRJ_NAME**: `intelligent_crm_mgmt`（人类可读的项目标题）
2. **SPEC_PRJ_DESC**: `面向软件集成商的 B2B CRM 系统，支持全国分布式销售团队管理，涵盖多品类软件产品目录、复杂收费模型管理；集成 AI 能力实现销售辅助决策、客户风险管控、应收应付账款追踪、业务预测分析等企业级功能`（业务语义，1-3句，≤200字；不写技术栈/实现细节）
3. **SPEC_PRJ_ROOT_DIR**: `/Users/bowhead/ai_study_spec/intelligent_crm_mgmt`
4. **SPEC_PRJ_LEVEL**: `L1-STREAMLINED`
5. **SPEC_USER_COLLABORATION_MODE**: `C2-PARTICIPATE`
6. **SPEC_PRJ_ENTRYPOINTS**: `MIXED`（`WEB_APP`/`API`/`JOB`/`CLI`/`LIB`/`MIXED`/`TBD`）

## 阶段状态 (3个)

### Stage 1: REQUIREMENTS
- **状态**: `REFINED`
- **开始时间**: `2026-02-05 01:15:00`
- **完成时间**: `2026-02-05 18:45:00`

### Stage 2: DESIGN
- **状态**: `REFINED`
- **开始时间**: `2026-02-05 01:25:00`
- **完成时间**: `2026-02-05 19:05:00`

### Stage 3: VERIFICATION
- **状态**: `REFINED`
- **开始时间**: `2026-02-05 01:30:00`
- **完成时间**: `2026-02-05 19:15:00`

---

*最后更新: 2026-02-05 10:05:00*
