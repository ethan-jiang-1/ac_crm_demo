# exec_spec_sub_plan.md

> SUBPLAN_KEY: SLICE:VS-MOBILE-001

## 元信息
- Summary: 实现移动端专项功能，包含GPS签到、拜访拍照、语音转文字、离线模式
- Confidence Threshold: 85%
- SubPlan Type: SLICE
- Primary Goal: GOAL-MOBILE-001
- Slice ID: VS-MOBILE-001
- Estimated Rounds: 3-4

## 📚 必读文档
- `spec/verification/VS-MOBILE-001/goal.md`
- `spec/verification/VS-MOBILE-001/sc.md`
- `spec/requirements/user_stories_mobile.md` (US-MOBILE-001)
- `spec/requirements/acceptance_criteria_mobile.md` (AC-MOBILE-001~004)

## Goal（目标）
- What: 实现移动端专项功能，支持销售代表在外勤场景下完成GPS签到/签退、拜访拍照上传、语音转文字录入跟进记录、离线模式操作与同步
- Why: 销售代表大部分时间在外拜访客户，需要便捷记录拜访轨迹，同时满足报销和管理需求；移动端功能可大幅提升外勤工作效率
- Boundary / Out of Scope: 
  - 范围外：独立的原生APP开发（使用PWA/响应式Web）
  - 范围外：高精度室内定位
  - 范围外：多语言语音识别（优先中文）
  - 范围外：离线地图功能

## Strategy（手段）
- Strategy Summary: 采用PWA（渐进式Web应用）架构，利用浏览器原生API实现GPS定位、相机调用、语音输入。离线模式通过Service Worker + IndexedDB实现数据缓存和同步
- Key Decisions / Constraints:
  - GPS定位：使用HTML5 Geolocation API，室内信号弱时允许手动选择地址
  - 拍照功能：调用设备相机，照片附加时间/地理位置水印（Canvas绘制）
  - 语音识别：集成Web Speech API（浏览器支持）或第三方服务（讯飞/百度）
  - 离线存储：IndexedDB存储待同步数据，联网后自动批量同步
  - 冲突处理：乐观锁机制，版本号比对，差异展示让用户决策
- Integration Points:
  - 依赖 US-AUTH-001 获取用户身份
  - 关联客户模块，照片关联到客户跟进记录
  - 语音转文字结果写入跟进记录模块
### Shared Decisions Impact
- Impact: NONE
- Decision Requests (if any):
  - 无
- Risks & Recovery Signals:
  - 风险：浏览器GPS权限被拒绝 → 信号：提供手动地址输入降级方案
  - 风险：语音识别准确率低 → 信号：标记置信度低词组，支持手动编辑
  - 风险：离线数据量大导致同步慢 → 信号：分片同步，进度提示

## Acceptance（验收）
- DoD (Pass):
  - GPS签到获取位置并显示地址，记录时间
  - 拍照自动附加时间/地理水印，关联客户跟进记录
  - 语音转文字准确率 > 80%，支持编辑后保存
  - 离线操作数据本地缓存，联网后自动同步
  - 同步冲突时展示差异，支持用户选择版本
  - 单元测试覆盖率 ≥ 70%
- Failure Signals:
  - GPS定位偏差 > 500米
  - 语音识别准确率 < 70%
  - 离线数据丢失或同步后重复
  - 照片水印信息缺失
- Evidence Shape: 真机/模拟器测试录屏，验证GPS/拍照/语音/离线各场景

## User Story (expanded)
- Source: `spec/requirements/user_stories_mobile.md` (US-MOBILE-001)
- NOTE: expanded = full verbatim blocks (no summary); Source-only is FAIL.
- Snapshot (full blocks, keep original order; one block per US):

---
id: US-MOBILE-001
sn: MOBILE
---

## US-MOBILE-001: 外勤签到与轨迹

**业务背景**：
销售代表大部分时间在外拜访客户，需要便捷记录拜访轨迹，同时满足报销和管理需求。

**As a** 销售代表  
**I want** 在移动端完成客户拜访签到和签退  
**So that** 记录外勤轨迹，方便报销和管理

**INVEST 六维度评估**：
- **Independent（独立）**: 签到功能相对独立
- **Negotiable（可协商）**: 签到方式和验证规则可配置
- **Valuable（有价值）**: 简化外勤记录流程
- **Estimable（可估算）**: 规模 M，1-2周
- **Small（小）**: 签到和轨迹记录功能
- **Testable（可测试）**: 通过 AC-MOBILE-001~004 验证

**规模**: M  
**依赖**: US-AUTH-001（需登录）  
**相关 AC**: AC-MOBILE-001, AC-MOBILE-002, AC-MOBILE-003, AC-MOBILE-004

---

*文档: user_stories_mobile.md | US数量: 1 | 最后更新: 2026-02-05 18:35:00*

## Acceptance Criteria (expanded)
- Source: `spec/requirements/acceptance_criteria_mobile.md` (AC-MOBILE-001~004)
- NOTE: expanded = full verbatim AC list; Source-only is FAIL.
- Snapshot (full list, keep original numbering and grouping):

---
id: AC-MOBILE-001
sn: MOBILE
source_us: US-MOBILE-001
---

## AC-MOBILE-001: GPS签到功能

**Given** 销售代表到达客户现场，打开移动端
**When** 点击"签到"按钮
**Then** 系统获取当前GPS位置，显示地址信息，要求确认后完成签到，并记录时间

**And** 异常场景 - GPS信号弱:
**Given** 销售代表在信号较弱的室内
**When** 点击签到
**Then** 系统提示"GPS信号较弱，建议到窗边或室外重试"，或允许手动选择附近地址

---

## AC-MOBILE-002: 拜访拍照上传

**Given** 销售代表正在客户现场
**When** 点击"拍照"并拍摄门头照/名片/现场照片
**Then** 照片自动附加时间水印和地理位置，上传后关联到该客户跟进记录

---

## AC-MOBILE-003: 语音转文字录入

**Given** 销售代表刚结束客户沟通
**When** 点击"语音记录"并口述沟通内容
**Then** 系统将语音转换为文字，销售可编辑后保存为跟进记录

**And** 边界条件 - 语音识别不准确:
**Given** 现场环境嘈杂导致识别错误较多
**When** 销售查看转换结果
**Then** 系统标记置信度低的词组，方便快速定位修正

---

## AC-MOBILE-004: 离线模式支持

**Given** 销售代表在网络信号差的区域
**When** 使用移动端功能（查看客户信息、录入跟进记录）
**Then** 系统支持离线操作，数据本地存储

**And** 正常场景 - 联网后自动同步:
**Given** 销售代表已离线录入3条跟进记录
**When** 手机重新连接到网络
**Then** 系统自动将离线数据同步到云端，并提示"已同步3条记录"

**And** 异常场景 - 同步冲突:
**Given** 离线期间该客户在PC端已被其他同事修改
**When** 移动端联网同步
**Then** 系统提示"该客户信息有更新"，展示差异，让用户选择保留哪个版本或合并

## Scenario Collection (expanded)
- Source: `spec/verification/VS-MOBILE-001/sc.md`
- NOTE: expanded = full verbatim scenarios; Source-only is FAIL.
- Snapshot (full block, keep original headings/format; paste verbatim):

---
id: SC-MOBILE-001
sn: MOBILE
slice_id: VS-MOBILE-001
primary_us: US-MOBILE-001
source_us:
  - US-MOBILE-001
---

# Scenario Collection - 移动端专项场景

> **对应 GOAL**: [GOAL-MOBILE-001](./goal.md)  
**主 US**: US-MOBILE-001

---

## Scenarios

### Scenario: GPS签到

**Given** 销售到达客户现场  
**When** 打开APP点击"签到"  
**Then** 应获取当前GPS位置  
**And** 显示地址信息并记录时间

---

### Scenario: 拍照上传

**Given** 销售在客户现场  
**When** 拍摄门头照/名片/现场照片  
**Then** 照片应自动附加时间水印  
**And** 上传到该客户跟进记录

---

### Scenario: 语音录入跟进记录

**Given** 销售刚结束客户沟通  
**When** 点击语音按钮并口述内容  
**Then** 系统应转换为文字  
**And** 销售可编辑后保存

---

### Scenario: 离线模式同步

**Given** 销售在网络信号差区域  
**When** 录入跟进记录  
**Then** 数据应本地缓存  
**And** 联网后自动同步到云端

---

## Coverage (AC/DoD → Scenario)

| AC/DoD 条目 | 覆盖场景 |
|-------------|----------|
| GPS签到 | GPS签到 |
| 拍照上传 | 拍照上传 |
| 语音录入 | 语音录入跟进记录 |
| 离线模式 | 离线模式同步 |

---

*最后更新: 2026-02-05*

## Runnable Demo Gate
- Run: 使用手机浏览器访问 `/mobile/checkin` 和 `/mobile/visit` 页面
- Observe: 
  - 点击签到获取GPS位置并显示地址
  - 拍照后照片带时间/位置水印
  - 语音输入转换为文字，支持编辑
  - 开启飞行模式录入数据，关闭后自动同步
- Evidence: 手机测试录屏，验证各场景正常

## SSOT Backfill
- Backfill Facts:
  - 确认第三方语音服务商（讯飞/百度/腾讯云）及API密钥配置
  - 确认GPS到地址的逆地理编码服务
  - 确认IndexedDB存储配额和清理策略
  - 确认照片压缩比例和存储策略

## GOAL_COVERAGE + 注释指引
- primary_us: US-MOBILE-001
- source_us: US-MOBILE-001
- sc_ref: SC-MOBILE-001
- (optional) source_vs: VS-MOBILE-001
- (optional) upstream_us: US-AUTH-001

## Code Trace Guidance
- Use `GOAL/TRACE` Canonical Block from below; place in file header (top ~30 lines).
- Tie comments to `primary_us/source_us/sc_ref` and this slice `GOAL`.
- Before Round 1, run DRY guard; if `NO_DELTA`, do not change code (record-only).
- Traceability Contract below is SSOT; markers must be derived from it.

## Code Trace（Execution Phase｜执行期）
- Core files:
  - `backend/app/api/v1/endpoints/mobile_checkin.py`
  - `backend/app/services/location_service.py`
  - `backend/app/services/voice_service.py`
  - `backend/app/services/sync_service.py`
  - `frontend/src/pages/Mobile/CheckIn.tsx`
  - `frontend/src/pages/Mobile/PhotoCapture.tsx`
  - `frontend/src/pages/Mobile/VoiceNote.tsx`
  - `frontend/src/services/offlineStorage.ts`

- Canonical Block (Single-goal):
  ```python
  # GOAL/TRACE: GOAL-MOBILE-001 | VS-MOBILE-001
  # primary_us: US-MOBILE-001 | source_us: US-MOBILE-001
  # sc_ref: SC-MOBILE-001
  # Impl: 移动端专项 - GPS签到/拍照/语音/离线
  ```

### Traceability Contract (Required)
- SUBPLAN_REF: `_exec_specs/_current/_subplans_slices/VS-MOBILE-001/exec_spec_sub_plan.md`
- US_LIST: US-MOBILE-001
- AC_LIST: AC-MOBILE-001, AC-MOBILE-002, AC-MOBILE-003, AC-MOBILE-004
- GOAL_ID: GOAL-MOBILE-001
- SC_REF: SC-MOBILE-001
- SLICE_ID: VS-MOBILE-001
- TARGET_FILES:
  - `backend/app/api/v1/endpoints/mobile_checkin.py`
  - `backend/app/services/location_service.py`
  - `backend/app/services/voice_service.py`
  - `backend/app/services/sync_service.py`
  - `frontend/src/pages/Mobile/CheckIn.tsx`
  - `frontend/src/pages/Mobile/PhotoCapture.tsx`
  - `frontend/src/pages/Mobile/VoiceNote.tsx`
  - `frontend/src/services/offlineStorage.ts`
  - `frontend/src/components/Mobile/OfflineIndicator.tsx`
  - `tests/backend/test_mobile_services.py`
  - `tests/frontend/MobileCheckIn.test.tsx`

## Runtime Variables Binding（Execution Phase｜执行期）
> Keys must match AICTXT `Config Contract (Env Vars)` via Dashboard `EFFECTIVE_POLICY`（若 AICTXT 写 `NO_DEDICATED_PORTS`，在此说明"复用系统端口/外部配置"，不要自造变量）
- Reference: 系统统一端口配置（8000后端 / 3000前端）
- Policy Notes (from AICTXT, if any): PWA使用HTTPS才能调用相机/语音API
- Policy Actions Table（覆写 AICTXT 表中每个 key，包括 `NO_DEDICATED_PORTS` Sentinel）:
  | AICTXT Key | Action | Rationale / Evidence Pointer |
  |------------|--------|------------------------------|
  | NO_DEDICATED_PORTS | 复用系统端口 | 移动端功能作为PWA集成到现有Web服务 |
  | VOICE_API_KEY | 配置第三方语音服务密钥 | 讯飞/百度语音识别API认证 |
  | GEOCODING_API_KEY | 配置逆地理编码服务 | GPS坐标转地址需要 |

## Code Size Gate（Execution Phase｜执行期）
- `>600` 评估：YES（GPS+拍照+语音+离线，预估900-1100行）
- `>800` 必须分拆：NO（按功能分文件：CheckIn/PhotoCapture/VoiceNote/OfflineStorage各独立模块）

## SubPlan 启动协议（Execution Phase｜执行期）⭐ SUBPLAN_START_PROTOCOL
- 未提交变更收尾提交（如可提交）：确认HTTPS配置，安装语音SDK依赖
- 既有实现 delta 自检（DRY 守卫）：检查是否已有mobile相关代码；列出保留/新增/移除差值；若无差值写 NO_DELTA + 证据
- Dashboard Start 记录：创建work_item记录GOAL-MOBILE-001启动状态

## Round 计划
- Round 1: GPS签到功能 + 位置服务API + 逆地理编码
- Round 2: 拍照功能 + Canvas水印 + 文件上传
- Round 3: 语音识别集成 + 置信度标记 + 编辑保存
- Round 4: 离线存储 + 同步机制 + 冲突解决 + 测试覆盖

## 交付工件 × Evidence（推荐，初始预期）
- 移动端页面截图/录屏 → 保存在 `_exec_specs/_current/_evidence/VS-MOBILE-001/`
- GPS定位测试记录 → 真机测试截图
- 语音识别准确率测试 → 测试报告
- 离线同步测试录屏 → 飞行模式→联网同步过程
- 测试覆盖率报告 → jest coverage

## SubPlan 完结协议（Execution Phase｜执行期）⭐ SUBPLAN_COMPLETION_PROTOCOL
- DASHBOARD_UPDATE: 更新work_item状态为completed，记录实际耗时
- TESTS: 单元测试覆盖率 ≥ 70%，真机测试通过所有AC场景
- EVIDENCE: 移动端测试录屏、功能截图保存到evidence目录
- TRACEABILITY: 代码文件头部添加GOAL/TRACE注释，关联US/AC/SC
- NEXT: 准备进入VS-MOBILE-001验收，或转入下一个Slice开发
