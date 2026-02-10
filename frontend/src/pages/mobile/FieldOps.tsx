// GOAL/TRACE: GOAL-MOBILE-001 | VS-MOBILE-001 | US-MOBILE-001 | SC-MOBILE-001
import { useEffect, useRef, useState } from 'react';
import {
  Alert,
  Button,
  Card,
  Col,
  Divider,
  Input,
  List,
  Row,
  Select,
  Space,
  Tag,
  Typography,
  message,
} from 'antd';
import {
  AimOutlined,
  AudioOutlined,
  CameraOutlined,
  CloudSyncOutlined,
  EnvironmentOutlined,
} from '@ant-design/icons';
import { customerApi } from '../../services/api';
import type { Customer, PaginatedResponse } from '../../types/models';
import { unwrapApi } from '../../utils/api';
import {
  buildFollowUpContent,
  buildWatermarkText,
  formatCoords,
  isLowConfidence,
} from '../../utils/mobileUtils';
import {
  getCustomerCache,
  getOfflineRecords,
  removeOfflineRecord,
  saveCustomerCache,
  saveOfflineRecord,
  OfflineRecord,
} from '../../utils/mobileOffline';

const { Text } = Typography;
const { Option } = Select;

type GeoSnapshot = {
  latitude?: number | null;
  longitude?: number | null;
  accuracy?: number | null;
  address?: string;
};

type SpeechRecognitionType = typeof window.SpeechRecognition | typeof window.webkitSpeechRecognition;

const generateId = () => {
  if (typeof crypto !== 'undefined' && 'randomUUID' in crypto) {
    return crypto.randomUUID();
  }
  return `offline-${Date.now()}-${Math.random().toString(16).slice(2)}`;
};

const getCustomerItems = (payload: unknown): Customer[] => {
  const data = unwrapApi<PaginatedResponse<Customer> | Customer[] | { items?: Customer[] }>(payload);
  if (!data) return [];
  if (Array.isArray(data)) return data;
  if (typeof data === 'object' && data && 'items' in data) {
    const items = (data as { items?: Customer[] }).items;
    return Array.isArray(items) ? items : [];
  }
  return [];
};

export default function FieldOps() {
  const [online, setOnline] = useState(typeof navigator !== 'undefined' ? navigator.onLine : true);
  const [customers, setCustomers] = useState<Customer[]>([]);
  const [selectedCustomerId, setSelectedCustomerId] = useState<string | undefined>();
  const [selectedCustomer, setSelectedCustomer] = useState<Customer | null>(null);
  const [location, setLocation] = useState<GeoSnapshot>({});
  const [addressInput, setAddressInput] = useState('');
  const [loadingLocation, setLoadingLocation] = useState(false);
  const [photoPreview, setPhotoPreview] = useState<string | null>(null);
  const [photoNote, setPhotoNote] = useState('');
  const [voiceText, setVoiceText] = useState('');
  const [voiceConfidence, setVoiceConfidence] = useState<number | null>(null);
  const [listening, setListening] = useState(false);
  const [offlineRecords, setOfflineRecords] = useState<OfflineRecord[]>([]);
  const [conflicts, setConflicts] = useState<OfflineRecord[]>([]);
  const recognitionRef = useRef<SpeechRecognition | null>(null);

  const loadCustomers = async () => {
    if (online) {
      try {
        const response = await customerApi.list({ limit: 100 });
        const items = getCustomerItems(response);
        setCustomers(items);
        await saveCustomerCache(items);
      } catch (err) {
        message.error('加载客户列表失败，尝试使用离线缓存');
        const cached = await getCustomerCache<Customer>();
        setCustomers(cached || []);
      }
    } else {
      const cached = await getCustomerCache<Customer>();
      setCustomers(cached || []);
    }
  };

  const loadOfflineRecords = async () => {
    try {
      const records = await getOfflineRecords();
      setOfflineRecords(records || []);
    } catch {
      setOfflineRecords([]);
    }
  };

  useEffect(() => {
    loadCustomers();
    loadOfflineRecords();
  }, [online]);

  useEffect(() => {
    const handler = () => setOnline(navigator.onLine);
    window.addEventListener('online', handler);
    window.addEventListener('offline', handler);
    return () => {
      window.removeEventListener('online', handler);
      window.removeEventListener('offline', handler);
    };
  }, []);

  useEffect(() => {
    const selected = customers.find((item) => item.id === selectedCustomerId) || null;
    setSelectedCustomer(selected);
  }, [selectedCustomerId, customers]);

  const handleLocate = () => {
    if (!navigator.geolocation) {
      message.warning('当前浏览器不支持定位');
      return;
    }
    setLoadingLocation(true);
    navigator.geolocation.getCurrentPosition(
      (pos) => {
        const snapshot = {
          latitude: pos.coords.latitude,
          longitude: pos.coords.longitude,
          accuracy: pos.coords.accuracy,
        };
        setLocation(snapshot);
        const coords = formatCoords(snapshot.latitude, snapshot.longitude);
        if (coords) {
          setAddressInput(coords);
        }
        setLoadingLocation(false);
      },
      () => {
        setLoadingLocation(false);
        message.warning('GPS信号较弱，可手动输入地址');
      },
      { enableHighAccuracy: true, timeout: 8000 }
    );
  };

  const buildLocationSnapshot = (): GeoSnapshot => ({
    ...location,
    address: addressInput || location.address,
  });

  const queueFollowUp = async (record: OfflineRecord) => {
    await saveOfflineRecord(record);
    await loadOfflineRecords();
  };

  const submitFollowUp = async (follow_up_type: string, content: string) => {
    if (!selectedCustomerId) {
      message.warning('请先选择客户');
      return false;
    }
    const payload = {
      follow_up_type,
      content,
    };
    try {
      await customerApi.addFollowUp(selectedCustomerId, payload);
      message.success('已提交跟进记录');
      return true;
    } catch (err) {
      message.warning('提交失败，已转为离线保存');
      const offlineRecord: OfflineRecord = {
        id: generateId(),
        customer_id: selectedCustomerId,
        customer_name: selectedCustomer?.name,
        customer_updated_at: selectedCustomer?.updated_at,
        follow_up_type,
        content,
        created_at: new Date().toISOString(),
      };
      await queueFollowUp(offlineRecord);
      return false;
    }
  };

  const handleCheckIn = async (action: 'check_in' | 'check_out') => {
    // TRACE: GOAL-MOBILE-001 | AC-MOBILE-001
    const locationSnapshot = buildLocationSnapshot();
    if (!locationSnapshot.address) {
      message.warning('请先获取GPS或输入地址');
      return;
    }
    const content = buildFollowUpContent({
      type: action,
      note: action === 'check_in' ? '签到' : '签退',
      location: {
        ...locationSnapshot,
        captured_at: new Date().toISOString(),
      },
    });

    if (!online) {
      const offlineRecord: OfflineRecord = {
        id: generateId(),
        customer_id: selectedCustomerId || '',
        customer_name: selectedCustomer?.name,
        customer_updated_at: selectedCustomer?.updated_at,
        follow_up_type: action,
        content,
        created_at: new Date().toISOString(),
      };
      await queueFollowUp(offlineRecord);
      message.info('离线模式：签到记录已保存');
      return;
    }

    await submitFollowUp(action, content);
  };

  const applyWatermark = (imageUrl: string, watermark: string) =>
    new Promise<string>((resolve) => {
      const img = new Image();
      img.onload = () => {
        const canvas = document.createElement('canvas');
        canvas.width = img.width;
        canvas.height = img.height;
        const ctx = canvas.getContext('2d');
        if (!ctx) {
          resolve(imageUrl);
          return;
        }
        ctx.drawImage(img, 0, 0);
        ctx.fillStyle = 'rgba(0, 0, 0, 0.55)';
        ctx.fillRect(0, img.height - 60, img.width, 60);
        ctx.fillStyle = '#fff';
        ctx.font = '16px sans-serif';
        ctx.fillText(watermark || '移动端水印', 12, img.height - 22);
        resolve(canvas.toDataURL('image/jpeg', 0.9));
      };
      img.onerror = () => resolve(imageUrl);
      img.src = imageUrl;
    });

  const handlePhotoSelect = async (file: File | null) => {
    if (!file) return;
    const reader = new FileReader();
    reader.onload = async () => {
      const raw = reader.result as string;
      const watermark = buildWatermarkText(addressInput, new Date().toISOString());
      const stamped = await applyWatermark(raw, watermark);
      setPhotoPreview(stamped);
    };
    reader.readAsDataURL(file);
  };

  const handleUploadPhoto = async () => {
    // TRACE: GOAL-MOBILE-001 | AC-MOBILE-002
    if (!photoPreview) {
      message.warning('请先拍照');
      return;
    }
    const content = buildFollowUpContent({
      type: 'photo',
      note: photoNote,
      image: photoPreview,
      location: {
        ...buildLocationSnapshot(),
        captured_at: new Date().toISOString(),
      },
    });
    if (!online) {
      const offlineRecord: OfflineRecord = {
        id: generateId(),
        customer_id: selectedCustomerId || '',
        customer_name: selectedCustomer?.name,
        customer_updated_at: selectedCustomer?.updated_at,
        follow_up_type: 'photo',
        content,
        created_at: new Date().toISOString(),
      };
      await queueFollowUp(offlineRecord);
      message.info('离线模式：照片记录已保存');
      return;
    }
    await submitFollowUp('photo', content);
  };

  const setupSpeechRecognition = () => {
    const SpeechRecognitionConstructor = (window.SpeechRecognition ||
      window.webkitSpeechRecognition) as SpeechRecognitionType | undefined;
    if (!SpeechRecognitionConstructor) {
      message.warning('浏览器不支持语音识别');
      return null;
    }
    const recognition = new SpeechRecognitionConstructor();
    recognition.lang = 'zh-CN';
    recognition.interimResults = false;
    recognition.maxAlternatives = 1;
    recognition.onresult = (event: SpeechRecognitionEvent) => {
      const result = event.results[0][0];
      setVoiceText(result.transcript || '');
      setVoiceConfidence(result.confidence ?? null);
      setListening(false);
    };
    recognition.onerror = () => {
      setListening(false);
      message.error('语音识别失败，请重试');
    };
    recognition.onend = () => setListening(false);
    recognitionRef.current = recognition;
    return recognition;
  };

  const handleStartVoice = () => {
    const recognition = recognitionRef.current || setupSpeechRecognition();
    if (!recognition) return;
    setListening(true);
    recognition.start();
  };

  const handleStopVoice = () => {
    recognitionRef.current?.stop();
    setListening(false);
  };

  const handleSaveVoice = async () => {
    // TRACE: GOAL-MOBILE-001 | AC-MOBILE-003
    if (!voiceText) {
      message.warning('请先录入语音内容');
      return;
    }
    const content = buildFollowUpContent({
      type: 'voice',
      transcript: voiceText,
      confidence: voiceConfidence ?? undefined,
      low_confidence: isLowConfidence(voiceConfidence ?? undefined),
      location: {
        ...buildLocationSnapshot(),
        captured_at: new Date().toISOString(),
      },
    });
    if (!online) {
      const offlineRecord: OfflineRecord = {
        id: generateId(),
        customer_id: selectedCustomerId || '',
        customer_name: selectedCustomer?.name,
        customer_updated_at: selectedCustomer?.updated_at,
        follow_up_type: 'voice',
        content,
        created_at: new Date().toISOString(),
      };
      await queueFollowUp(offlineRecord);
      message.info('离线模式：语音记录已保存');
      return;
    }
    await submitFollowUp('voice', content);
  };

  const checkConflict = async (record: OfflineRecord) => {
    if (!record.customer_updated_at) {
      return false;
    }
    try {
      const response = await customerApi.get(record.customer_id);
      const data = response.data?.data || response.data;
      const updatedAt = data?.updated_at || null;
      if (updatedAt && updatedAt !== record.customer_updated_at) {
        setConflicts((prev) => [...prev, record]);
        return true;
      }
      return false;
    } catch {
      return false;
    }
  };

  const processRecord = async (record: OfflineRecord, force = false) => {
    if (!force) {
      const conflict = await checkConflict(record);
      if (conflict) {
        return;
      }
    }
    await customerApi.addFollowUp(record.customer_id, {
      follow_up_type: record.follow_up_type,
      content: record.content,
    });
    await removeOfflineRecord(record.id);
    await loadOfflineRecords();
  };

  const syncOffline = async () => {
    // TRACE: GOAL-MOBILE-001 | AC-MOBILE-004
    if (!online) {
      message.warning('当前离线，无法同步');
      return;
    }
    if (!offlineRecords.length) {
      message.info('暂无离线记录');
      return;
    }
    for (const record of offlineRecords) {
      try {
        await processRecord(record);
      } catch {
        message.error('同步失败，请稍后重试');
        break;
      }
    }
    message.success('同步完成');
  };

  const resolveConflict = async (record: OfflineRecord, action: 'keep' | 'discard') => {
    if (action === 'discard') {
      await removeOfflineRecord(record.id);
      setConflicts((prev) => prev.filter((item) => item.id !== record.id));
      await loadOfflineRecords();
      return;
    }
    try {
      await processRecord(record, true);
      setConflicts((prev) => prev.filter((item) => item.id !== record.id));
    } catch {
      message.error('强制同步失败');
    }
  };

  const hasLowConfidence = isLowConfidence(voiceConfidence ?? undefined);
  const currentAddress = addressInput || location.address || '';

  return (
    <div style={{ padding: 16 }}>
      <Row justify="space-between" align="middle" style={{ marginBottom: 16 }}>
        <Col>
          <Space>
            <Tag color={online ? 'green' : 'red'}>{online ? '在线' : '离线'}</Tag>
            <Text strong>移动外勤助手</Text>
          </Space>
        </Col>
        <Col>
          <Button icon={<CloudSyncOutlined />} onClick={syncOffline} disabled={!offlineRecords.length}>
            同步离线数据
          </Button>
        </Col>
      </Row>

      {!online && (
        <Alert
          type="warning"
          message="当前处于离线模式"
          description="操作将保存至离线队列，联网后自动同步。"
          style={{ marginBottom: 16 }}
        />
      )}

      <Card size="small" title="选择客户">
        <Select
          showSearch
          placeholder="选择客户"
          style={{ width: '100%' }}
          value={selectedCustomerId}
          onChange={(value) => setSelectedCustomerId(value)}
          optionFilterProp="children"
        >
          {customers.map((customer) => (
            <Option key={customer.id} value={customer.id}>
              {customer.name}
            </Option>
          ))}
        </Select>
        {selectedCustomer && (
          <div style={{ marginTop: 8, color: '#666', fontSize: 12 }}>
            客户地址：{selectedCustomer.address || '-'} | 最近更新时间：{selectedCustomer.updated_at || '-'}
          </div>
        )}
      </Card>

      <Row gutter={16} style={{ marginTop: 16 }}>
        <Col xs={24} lg={12}>
          <Card size="small" title="GPS签到/签退">
            <Space direction="vertical" style={{ width: '100%' }}>
              <Input
                prefix={<EnvironmentOutlined />}
                placeholder="地址（可手动输入）"
                value={currentAddress}
                onChange={(event) => setAddressInput(event.target.value)}
              />
              <Space>
                <Button icon={<AimOutlined />} loading={loadingLocation} onClick={handleLocate}>
                  获取GPS
                </Button>
                <Button type="primary" onClick={() => handleCheckIn('check_in')}>
                  签到
                </Button>
                <Button danger onClick={() => handleCheckIn('check_out')}>
                  签退
                </Button>
              </Space>
              {location.latitude && (
                <Text type="secondary">
                  坐标：{formatCoords(location.latitude, location.longitude)} | 精度 {Math.round(location.accuracy || 0)}m
                </Text>
              )}
            </Space>
          </Card>
        </Col>

        <Col xs={24} lg={12}>
          <Card size="small" title="拜访拍照上传">
            <Space direction="vertical" style={{ width: '100%' }}>
              <input
                type="file"
                accept="image/*"
                capture="environment"
                onChange={(event) => handlePhotoSelect(event.target.files?.[0] || null)}
              />
              {photoPreview && (
                <img
                  src={photoPreview}
                  alt="photo"
                  style={{ width: '100%', borderRadius: 6, border: '1px solid #eee' }}
                />
              )}
              <Input.TextArea
                rows={2}
                placeholder="备注（可选）"
                value={photoNote}
                onChange={(event) => setPhotoNote(event.target.value)}
              />
              <Button type="primary" icon={<CameraOutlined />} onClick={handleUploadPhoto}>
                上传并关联跟进
              </Button>
            </Space>
          </Card>
        </Col>
      </Row>

      <Row gutter={16} style={{ marginTop: 16 }}>
        <Col xs={24} lg={12}>
          <Card size="small" title="语音转文字">
            <Space direction="vertical" style={{ width: '100%' }}>
              <Space>
                <Button
                  type="primary"
                  icon={<AudioOutlined />}
                  onClick={handleStartVoice}
                  disabled={listening}
                >
                  开始录音
                </Button>
                <Button onClick={handleStopVoice} disabled={!listening}>
                  停止
                </Button>
                {hasLowConfidence && <Tag color="orange">低置信度</Tag>}
              </Space>
              <Input.TextArea
                rows={4}
                placeholder="语音转文字结果"
                value={voiceText}
                onChange={(event) => setVoiceText(event.target.value)}
              />
              <Button type="primary" onClick={handleSaveVoice}>
                保存为跟进记录
              </Button>
              {voiceConfidence != null && (
                <Text type="secondary">识别置信度：{Math.round(voiceConfidence * 100)}%</Text>
              )}
            </Space>
          </Card>
        </Col>
        <Col xs={24} lg={12}>
          <Card size="small" title={`离线队列 (${offlineRecords.length})`}>
            <List
              dataSource={offlineRecords}
              locale={{ emptyText: '暂无离线记录' }}
              renderItem={(record) => (
                <List.Item
                  actions={[
                    <Button size="small" key="remove" onClick={() => removeOfflineRecord(record.id).then(loadOfflineRecords)}>
                      删除
                    </Button>,
                  ]}
                >
                  <List.Item.Meta
                    title={`${record.follow_up_type} - ${record.customer_name || record.customer_id}`}
                    description={`记录时间：${new Date(record.created_at).toLocaleString('zh-CN')}`}
                  />
                </List.Item>
              )}
            />
            <Divider />
            <Text type="secondary">
              离线数据会在联网后自动同步，若客户信息已被更新会提示冲突。
            </Text>
          </Card>
        </Col>
      </Row>

      {conflicts.length > 0 && (
        <Card size="small" title="同步冲突处理" style={{ marginTop: 16 }}>
          <List
            dataSource={conflicts}
            renderItem={(record) => (
              <List.Item
                actions={[
                  <Button key="keep" type="primary" onClick={() => resolveConflict(record, 'keep')}>
                    保留本地
                  </Button>,
                  <Button key="discard" danger onClick={() => resolveConflict(record, 'discard')}>
                    放弃
                  </Button>,
                ]}
              >
                <List.Item.Meta
                  title={`客户 ${record.customer_name || record.customer_id} 已更新`}
                  description="系统检测到该客户信息在离线期间发生变更，请选择处理方式。"
                />
              </List.Item>
            )}
          />
        </Card>
      )}
    </div>
  );
}
