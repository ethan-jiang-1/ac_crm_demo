# SC-FIN-001: 财务应收场景集合

## 场景 1: 应收账款账龄分析

### SC-FIN-001-01: 查看账龄分析
**Given**: 财务人员已登录并有权限
**When**: 调用 GET /api/v1/finance/receivables/aging
**Then**: 返回账龄分析数据
```json
{
  "summary": {
    "total_outstanding": 150000.00,
    "total_orders": 25,
    "as_of": "2026-02-06T..."
  },
  "aging_buckets": {
    "current": 80000.00,
    "days_1_30": 40000.00,
    "days_31_60": 20000.00,
    "days_61_90": 10000.00,
    "days_91_180": 0,
    "days_over_180": 0
  },
  "aging_percentages": {...}
}
```

### SC-FIN-001-02: 按客户查看应收
**Given**: 有多个客户的未收订单
**When**: 调用 GET /api/v1/finance/receivables/by-customer
**Then**: 返回按客户分组的应收统计

## 场景 2: 回款计划对比

### SC-FIN-001-03: 月度回款对比
**Given**: 本月有10笔计划回款
**When**: 调用 GET /api/v1/finance/receivables/plan-vs-actual
**Then**: 返回计划vs实际对比数据
```json
{
  "period": {"start": "...", "end": "..."},
  "planned": {"count": 10, "amount": 100000},
  "actual": {"count": 8, "amount": 85000},
  "variance": {"amount": -15000, "percentage": 85.0},
  "status": "at_risk"
}
```

## 场景 3: 催收任务管理

### SC-FIN-001-04: 创建催收任务
**Given**: 销售代表需要催收某订单
**When**: 调用 POST /api/v1/finance/collection-tasks
**Then**: 创建催收任务并分配

### SC-FIN-001-05: 记录催收结果
**Given**: 销售已联系客户
**When**: 调用 PATCH /api/v1/finance/collection-tasks/{id}
**Then**: 更新任务状态和跟进信息

### SC-FIN-001-06: 客户拒绝付款
**Given**: 客户表示无力付款
**When**: 更新任务状态为"refused"
**Then**: 自动升级风险等级，通知主管

## 场景 4: 智能提醒

### SC-FIN-001-07: 到期前提醒
**Given**: 账款将在3天后到期
**When**: 系统每日运行提醒检查
**Then**: 向负责销售发送提醒

### SC-FIN-001-08: 逾期升级
**Given**: 账款已逾期7天未处理
**When**: 系统运行升级检查
**Then**: 自动升级给销售主管
