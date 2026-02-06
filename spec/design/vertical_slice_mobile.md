---
id: VS-MOBILE-001
sn: MOBILE
source_us: US-MOBILE-001
---

## VS-MOBILE-001: 移动端专项垂直切片

> **Visual UI**: yes  
> **可交付结果**: 销售代表在移动端完成外勤签到、拍照上传、语音录入跟进记录

---

### 价值主张 (Value Proposition)
**作为** 销售代表，**我希望** 在移动端完成客户拜访记录，**以便** 记录外勤轨迹，方便报销和管理。

---

### Value Path 四向度

#### D1 - 前端交互 (Frontend Interaction)
- **签到签退**: GPS定位确认、地址显示、拍照上传
- **拜访记录**: 语音转文字录入、照片上传（门头/名片/现场）
- **离线模式**: 无网络时本地存储、联网后自动同步
- **快捷入口**: 首页今日待办、快速跟进按钮

#### D2 - 数据流转 (Data Flow)
- **输入**: GPS坐标、照片、语音、跟进内容
- **处理**:
  - GPS签到：获取位置 → 地址解析 → 记录时间
  - 语音转写：语音 → 文字 → 编辑确认 → 保存
  - 离线存储：本地缓存 → 联网检测 → 批量同步
- **输出**: 签到记录、跟进记录、拜访轨迹

#### D3 - 后端处理 (Backend Processing)
- **位置服务**: GPS坐标解析、地址转换
- **语音服务**: 语音识别API调用
- **文件存储**: 照片上传OSS/对象存储
- **同步机制**: 离线数据合并、冲突处理

#### D4 - 结果反馈 (Result Feedback)
- **签到**: 显示签到成功、地址确认、打卡时间
- **语音**: 转写文字展示、置信度标记、编辑后保存
- **同步**: 同步成功提示、冲突时展示差异选择
- **离线**: 离线状态提示、已缓存数量显示

---

### 设计输入索引 (Design Inputs Index)

| 输入类型 | 文档 | 说明 |
|---------|------|------|
| **SD** | `system_design_architecture.md` | 移动端架构 |
| **DM** | `data_model_core.md#DM-TABLE-008` | 跟进记录表 |
| **UID** | `ui_design_guidelines.md#UID-LAYOUT-001` | 移动端布局 |
| **CONTRACT** | `contract_api.md` | （待补充移动端接口）|

---

### Entry Points
| 入口 | 类型 | 业务描述 |
|------|------|---------|
| 移动端首页 | Mobile | 今日待办和快捷入口 |
| 签到页面 | Mobile | 外勤签到签退 |

---

### KISS 架构组件
- **Mobile App**: React Native 移动端应用
- **BFF**: API Gateway
- **Backend**: cust-service / sale-service
- **AI**: 语音识别服务
- **Data**: PostgreSQL + OSS (文件存储)
