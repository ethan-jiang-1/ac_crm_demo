# exec_evidence.md

> SUBPLAN_KEY: SLICE:VS-CUST-001  
> 关联 SubPlan: `exec_spec_sub_plan.md`

---

## 📋 元信息
- Slice ID: VS-CUST-001
- Primary Goal: GOAL-CUST-001
- Status: PENDING (待执行)
- Created: 2026-02-06
- Last Updated: 2026-02-06

---

## 🎯 需求追溯表

| ID | 类型 | 来源 | 状态 | 验证方式 |
|----|------|------|------|----------|
| US-CUST-001 | User Story | user_stories_cust.md | ⬜ PENDING | E2E Test |
| US-CUST-002 | User Story | user_stories_cust.md | ⬜ PENDING | E2E Test |
| AC-CUST-001 | Acceptance Criteria | acceptance_criteria_cust.md | ⬜ PENDING | Unit + E2E |
| AC-CUST-002 | Acceptance Criteria | acceptance_criteria_cust.md | ⬜ PENDING | Unit + E2E |
| AC-CUST-003 | Acceptance Criteria | acceptance_criteria_cust.md | ⬜ PENDING | Unit + E2E |
| AC-CUST-004 | Acceptance Criteria | acceptance_criteria_cust.md | ⬜ PENDING | Unit + E2E |
| SC-CUST-001 | Scenario | sc.md | ⬜ PENDING | BDD Test |

---

## 📝 执行记录

### Round 1: 数据模型设计 + 客户CRUD API 实现
- **时间**: 待记录
- **状态**: ⬜ NOT_STARTED
- **交付物**:
  - [ ] `backend/app/models/customer.py`
  - [ ] `backend/app/api/v1/customer.py` (CRUD endpoints)
  - [ ] `backend/app/schemas/customer.py`
  - [ ] `backend/tests/test_customer.py` (基础测试)
- **测试覆盖率**: 待记录
- **问题/备注**: 

### Round 2: 客户列表页 + 详情页前端
- **时间**: 待记录
- **状态**: ⬜ NOT_STARTED
- **交付物**:
  - [ ] `frontend/src/pages/customer/CustomerList.tsx`
  - [ ] `frontend/src/pages/customer/CustomerDetail.tsx`
  - [ ] `frontend/src/api/customer.ts`
- **联调结果**: 待记录
- **问题/备注**: 

### Round 3: 360°视图 - 跟进历史时间轴
- **时间**: 待记录
- **状态**: ⬜ NOT_STARTED
- **交付物**:
  - [ ] `backend/app/models/follow_up.py`
  - [ ] `backend/app/api/v1/follow_up.py`
  - [ ] `frontend/src/components/customer/CustomerTimeline.tsx`
- **AC-CUST-002 验证**: ⬜
- **问题/备注**: 

### Round 4: AI客户评分算法
- **时间**: 待记录
- **状态**: ⬜ NOT_STARTED
- **交付物**:
  - [ ] `backend/app/services/customer_scoring.py`
  - [ ] `backend/app/tasks/scoring_job.py` (定时任务)
  - [ ] RFM 算法实现
- **AC-CUST-003 验证**: ⬜
- **AC-CUST-004 验证**: ⬜
- **问题/备注**: 

### Round 5: 数据权限隔离
- **时间**: 待记录
- **状态**: ⬜ NOT_STARTED
- **交付物**:
  - [ ] `backend/app/core/permissions.py` (权限控制)
  - [ ] `backend/app/middleware/permission_middleware.py`
  - [ ] 权限测试矩阵
- **权限测试**: ⬜
- **问题/备注**: 

### Round 6: 集成测试 + 优化 + Evidence 收集
- **时间**: 待记录
- **状态**: ⬜ NOT_STARTED
- **交付物**:
  - [ ] 端到端测试报告
  - [ ] 性能优化记录
  - [ ] 最终覆盖率报告
- **最终覆盖率**: 待记录
- **问题/备注**: 

---

## 🧪 测试证据

### 单元测试覆盖率
```
待执行后填写
```

### E2E 测试截图
| 场景 | 截图 | 状态 |
|------|------|------|
| 客户创建 | 待添加 | ⬜ |
| 客户列表 | 待添加 | ⬜ |
| 客户详情-360°视图 | 待添加 | ⬜ |
| 跟进历史时间轴 | 待添加 | ⬜ |
| AI评分结果 | 待添加 | ⬜ |
| 权限隔离-销售视角 | 待添加 | ⬜ |
| 权限隔离-主管视角 | 待添加 | ⬜ |

### API 测试结果
```bash
# 待执行后填写
pytest backend/tests/test_customer.py -v
```

### 权限测试矩阵
| 角色 | 自己客户 | 团队成员客户 | 其他客户 |
|------|----------|--------------|----------|
| 销售 | 待验证 | 待验证 | 待验证 |
| 主管 | 待验证 | 待验证 | 待验证 |
| 高管 | 待验证 | 待验证 | 待验证 |

---

## 📁 交付工件清单

### 后端代码
- [ ] `backend/app/models/customer.py` - 客户数据模型
- [ ] `backend/app/models/follow_up.py` - 跟进记录模型
- [ ] `backend/app/api/v1/customer.py` - 客户API
- [ ] `backend/app/api/v1/follow_up.py` - 跟进API
- [ ] `backend/app/services/customer_service.py` - 客户服务
- [ ] `backend/app/services/customer_scoring.py` - 评分服务
- [ ] `backend/app/core/permissions.py` - 权限控制

### 前端代码
- [ ] `frontend/src/pages/customer/CustomerList.tsx`
- [ ] `frontend/src/pages/customer/CustomerDetail.tsx`
- [ ] `frontend/src/components/customer/CustomerTimeline.tsx`
- [ ] `frontend/src/components/customer/CustomerForm.tsx`
- [ ] `frontend/src/api/customer.ts`

### 测试代码
- [ ] `backend/tests/test_customer.py`
- [ ] `backend/tests/test_customer_scoring.py`
- [ ] `backend/tests/test_permissions.py`

### 数据库迁移
- [ ] `backend/alembic/versions/xxx_create_customers_table.py`
- [ ] `backend/alembic/versions/xxx_create_follow_ups_table.py`

---

## 🔗 可追溯性验证

### 代码标记检查
- [ ] 所有核心文件头部包含 GOAL/TRACE block
- [ ] 关键函数包含 US/AC 引用注释
- [ ] 提交信息包含 SUBPLAN_KEY 引用

### Traceability Contract 验证
| 字段 | 期望值 | 实际值 | 状态 |
|------|--------|--------|------|
| SUBPLAN_REF | VS-CUST-001 | 待验证 | ⬜ |
| US_LIST | US-CUST-001, US-CUST-002 | 待验证 | ⬜ |
| AC_LIST | AC-CUST-001~004 | 待验证 | ⬜ |
| GOAL_ID | GOAL-CUST-001 | 待验证 | ⬜ |
| SC_REF | SC-CUST-001 | 待验证 | ⬜ |

---

## ✅ 完结检查清单

- [ ] 所有 Round 完成
- [ ] 单元测试覆盖率 ≥ 70%
- [ ] 所有 AC 验证通过
- [ ] 权限测试通过
- [ ] 代码审查完成
- [ ] 文档更新完成
- [ ] Dashboard 状态更新

---

## 📝 备注

> 执行过程中遇到的问题、决策记录、技术债务等

---

*文档生成时间: 2026-02-06*  
*最后更新: 2026-02-06*
