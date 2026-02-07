# GOAL-RISK-001: 实现风控预警系统

## 目标描述
实现客户风险管理和预警系统，包括客户健康度评分、风险信号识别、自动预警和催收升级。

## 关联需求
- US-RISK-001: 客户风险预警
- US-RISK-002: 应收账款风险管控
- AC-RISK-001: 客户健康度评分模型
- AC-RISK-002: 风险信号识别与预警
- AC-RISK-003: 应收账款账龄分析
- AC-RISK-004: 逾期账款催收升级

## 技术方案

### 数据模型
1. **CustomerHealthScore** - 客户健康度评分
   - 综合评分(0-100)及四个维度：付款、互动、增长、满意度
   - 风险因素和积极因素记录
   - 历史分数追踪

2. **RiskAlert** - 风险预警
   - 预警类型和等级（低/中/高）
   - 风险信号类型（逾期/无互动/投诉等）
   - 处理状态跟踪

3. **RiskRule** - 风险规则配置
   - 可配置的触发条件
   - 自动化处理规则

### 服务层
1. **HealthScoreService** - 健康度评分服务
   - 多维度评分计算
   - 付款、互动、增长、满意度评分
   - 风险客户识别

2. **AlertService** - 预警服务
   - 风险信号检测
   - 预警生成和分配
   - 预警状态管理

### API 端点
- `GET /api/v1/risk/health-scores/{customer_id}` - 客户健康度
- `GET /api/v1/risk/health-scores` - 健康度汇总
- `GET /api/v1/risk/health-scores/at-risk` - 风险客户列表
- `GET /api/v1/risk/alerts` - 预警列表
- `POST /api/v1/risk/alerts/run-detection` - 运行风险检测
- `POST /api/v1/risk/alerts/{id}/acknowledge` - 确认预警
- `POST /api/v1/risk/alerts/{id}/resolve` - 解决预警

## 完成标准
- [x] 数据模型定义
- [x] 服务层实现
- [x] API 端点实现
- [x] 单元测试（13个测试）
- [ ] 集成测试
- [ ] 前端页面
