# GOAL-FIN-001: 实现财务应收系统

## 目标描述
实现完整的财务应收管理功能，包括应收账款账龄分析、回款计划跟踪、智能催收提醒和催收任务管理。

## 关联需求
- US-FIN-001: 应收应付全景视图
- US-FIN-002: 智能回款催收
- AC-FIN-001: 应收账款多维视图
- AC-FIN-002: 回款计划与实际对比
- AC-FIN-003: 智能回款催收提醒
- AC-FIN-004: 催收任务跟踪

## 技术方案

### 数据模型
1. **ReceivableAging** - 账龄分析缓存表
   - 按时间段分类：当前、1-30天、31-60天、61-90天、91-180天、180天以上
   - 风险等级评估

2. **CollectionTask** - 催收任务表
   - 任务分配、状态跟踪、升级管理
   - 跟进记录、承诺付款日期

3. **CollectionReminder** - 催收提醒表
   - 提醒类型：即将到期、已逾期、已升级
   - 阅读状态跟踪

### 服务层
1. **ReceivableService** - 应收款服务
   - 账龄分析计算
   - 按客户/销售分组统计
   - 回款计划与实际对比

2. **CollectionService** - 催收服务
   - 催收任务CRUD
   - 自动提醒调度
   - 升级管理

### API 端点
- `GET /api/v1/finance/receivables/aging` - 账龄分析
- `GET /api/v1/finance/receivables/by-customer` - 按客户统计
- `GET /api/v1/finance/receivables/plan-vs-actual` - 计划对比
- `POST /api/v1/finance/collection-tasks` - 创建催收任务
- `GET /api/v1/finance/collection-tasks` - 任务列表
- `PATCH /api/v1/finance/collection-tasks/{id}` - 更新任务
- `POST /api/v1/finance/collection-tasks/process-reminders` - 处理提醒

## 完成标准
- [x] 数据模型定义
- [x] 服务层实现
- [x] API 端点实现
- [x] 单元测试（17个测试）
- [ ] 集成测试
- [ ] 前端页面
