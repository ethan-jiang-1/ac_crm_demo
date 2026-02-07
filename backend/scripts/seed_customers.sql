-- 客户管理种子数据
-- 根据实际表结构插入数据

INSERT INTO customers (
    id, name, contact_name, phone, email, industry, scale, 
    region, address, status, source, score, tier, tags, 
    created_at, updated_at, last_contact_at
) VALUES
-- 潜在客户 (lead)
('cust-001', '阿里巴巴云计算有限公司', '张三', '13800138001', 'zhangsan@alibaba.com', '互联网', 'large', '华东', '杭州市余杭区文一西路969号', 'lead', 'website', 85, 'S', '大客户,云服务', NOW(), NOW(), NOW() - INTERVAL '5 days'),
('cust-002', '腾讯科技（深圳）有限公司', '李四', '13800138002', 'lisi@tencent.com', '互联网', 'large', '华南', '深圳市南山区腾讯大厦', 'lead', 'referral', 90, 'S', '微信生态,游戏', NOW(), NOW(), NOW() - INTERVAL '3 days'),
('cust-003', '北京字节跳动科技有限公司', '王五', '13800138003', 'wangwu@bytedance.com', '互联网', 'large', '华北', '北京市海淀区中关村', 'lead', 'exhibition', 88, 'A', '抖音,企业服务', NOW(), NOW(), NOW() - INTERVAL '7 days'),

-- 跟进中 (following)
('cust-004', '华为技术有限公司', '赵六', '13800138004', 'zhaoliu@huawei.com', '通信', 'large', '华南', '深圳市龙岗区华为基地', 'following', 'referral', 95, 'S', '企业云,5G', NOW(), NOW(), NOW() - INTERVAL '2 days'),
('cust-005', '美团点评有限公司', '钱七', '13800138005', 'qianqi@meituan.com', '互联网', 'large', '华北', '北京市朝阳区望京', 'following', 'website', 82, 'A', '本地生活,O2O', NOW(), NOW(), NOW() - INTERVAL '1 day'),
('cust-006', '京东集团', '孙八', '13800138006', 'sunba@jd.com', '电商', 'large', '华北', '北京市大兴区京东总部', 'following', 'exhibition', 87, 'S', '物流,供应链', NOW(), NOW(), NOW()),

-- 已报价 (quoted)
('cust-007', '小米科技有限公司', '周九', '13800138007', 'zhoujiu@xiaomi.com', '硬件', 'large', '华北', '北京市海淀区小米科技园', 'quoted', 'referral', 80, 'A', 'IoT,智能家居', NOW(), NOW(), NOW() - INTERVAL '4 days'),
('cust-008', '百度在线网络技术公司', '吴十', '13800138008', 'wushi@baidu.com', '互联网', 'large', '华北', '北京市海淀区百度大厦', 'quoted', 'website', 85, 'A', 'AI,自动驾驶', NOW(), NOW(), NOW() - INTERVAL '6 days'),

-- 谈判中 (negotiating)
('cust-009', '网易（杭州）网络有限公司', '郑一', '13800138009', 'zhengyi@netease.com', '互联网', 'medium', '华东', '杭州市滨江区网易大厦', 'negotiating', 'exhibition', 78, 'A', '游戏,音乐', NOW(), NOW(), NOW() - INTERVAL '2 days'),
('cust-010', '滴滴出行科技有限公司', '陈二', '13800138010', 'chener@didiglobal.com', '互联网', 'large', '华北', '北京市海淀区滴滴大厦', 'negotiating', 'referral', 83, 'A', '出行,大数据', NOW(), NOW(), NOW() - INTERVAL '3 days'),

-- 已签约 (signed) - 这些是存量客户
('cust-011', '中国平安保险集团', '林三', '13800138011', 'linsan@pingan.com.cn', '金融', 'large', '华南', '深圳市福田区平安金融中心', 'signed', 'website', 92, 'S', '保险,银行', NOW(), NOW(), NOW() - INTERVAL '30 days'),
('cust-012', '招商银行股份有限公司', '黄四', '13800138012', 'huangsi@cmbchina.com', '金融', 'large', '华南', '深圳市福田区招商银行大厦', 'signed', 'referral', 90, 'S', '零售银行,信用卡', NOW(), NOW(), NOW() - INTERVAL '45 days'),
('cust-013', '中国移动通信集团', '刘五', '13800138013', 'liuwu@chinamobile.com', '通信', 'large', '华北', '北京市西城区金融大街', 'signed', 'exhibition', 93, 'S', '运营商,5G', NOW(), NOW(), NOW() - INTERVAL '60 days'),

-- 已流失 (lost)
('cust-014', '唯品会（中国）有限公司', '杨六', '13800138014', 'yangliu@vipshop.com', '电商', 'medium', '华南', '广州市海珠区唯品会大厦', 'lost', 'website', 65, 'B', '特卖,品牌', NOW(), NOW(), NOW() - INTERVAL '90 days'),
('cust-015', '搜狐公司', '朱七', '13800138015', 'zhuqi@sohu.com', '互联网', 'medium', '华北', '北京市海淀区搜狐媒体大厦', 'lost', 'referral', 60, 'B', '媒体,视频', NOW(), NOW(), NOW() - INTERVAL '120 days')
ON CONFLICT (id) DO UPDATE SET
    status = EXCLUDED.status,
    score = EXCLUDED.score,
    updated_at = NOW();

-- 查看插入结果
SELECT 
    CASE status
        WHEN 'lead' THEN '潜在客户'
        WHEN 'following' THEN '跟进中'
        WHEN 'quoted' THEN '已报价'
        WHEN 'negotiating' THEN '谈判中'
        WHEN 'signed' THEN '已签约'
        WHEN 'lost' THEN '已流失'
    END as status_name,
    status,
    COUNT(*) as count 
FROM customers 
GROUP BY status 
ORDER BY count DESC;
