# SC-RISK-001: 风控预警场景集合

## 场景 1: 客户健康度评分

### SC-RISK-001-01: 计算健康度评分
**Given**: 客户有订单、互动记录
**When**: 调用 POST /api/v1/risk/health-scores/{id}/recalculate
**Then**: 返回综合评分和各维度评分
```json
{
  "overall_score": 85,
  "health_level": "healthy",
  "payment_score": 90,
  "interaction_score": 80,
  "growth_score": 85,
  "satisfaction_score": 85,
  "risk_factors": [],
  "positive_factors": ["付款及时，信用良好"]
}
```

### SC-RISK-001-02: 查看风险客户
**Given**: 系统已计算客户健康度
**When**: 调用 GET /api/v1/risk/health-scores/at-risk
**Then**: 返回健康等级为risk或high_risk的客户列表

## 场景 2: 风险预警

### SC-RISK-001-03: 付款逾期预警
**Given**: 某客户订单付款逾期15天
**When**: 系统运行风险检测
**Then**: 生成中等级预警，分配给负责销售

### SC-RISK-001-04: 客户流失预警
**Given**: A级客户45天无互动
**When**: 系统运行风险检测
**Then**: 生成低等级预警，建议联系客户

### SC-RISK-001-05: 处理预警
**Given**: 销售收到风险预警
**When**: 调用 POST /api/v1/risk/alerts/{id}/acknowledge
**Then**: 预警状态更新为acknowledged

## 场景 3: 催收升级

### SC-RISK-001-06: 到期前提醒
**Given**: 账款3天后到期
**When**: 系统运行催收调度
**Then**: 发送提醒给销售

### SC-RISK-001-07: 逾期升级
**Given**: 账款逾期7天
**When**: 系统运行升级检查
**Then**: 自动升级给主管

### SC-RISK-001-08: 严重逾期
**Given**: 账款逾期90天
**When**: 系统运行升级检查
**Then**: 升级给法务部门
