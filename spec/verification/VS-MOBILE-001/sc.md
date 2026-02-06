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
