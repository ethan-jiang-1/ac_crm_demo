import { useState, useEffect } from 'react';
import { Card, Badge, Button, List, Tag, Typography, Space, Alert, Collapse, Tooltip } from 'antd';
import type { BadgeProps } from 'antd';
import { CheckCircleOutlined, ExclamationCircleOutlined, SyncOutlined, DownloadOutlined, ClearOutlined, CodeOutlined } from '@ant-design/icons';
import { diagnostic, useDiagnostic, LogLevel } from '../services/diagnostic';
import type { LogEntry } from '../services/diagnostic';

const { Text, Paragraph } = Typography;
const { Panel } = Collapse;

export default function DiagnosticPanel() {
  const [health, setHealth] = useState<{
    checked: boolean;
    healthy?: boolean;
    message?: string;
    latency?: number;
    checking: boolean;
  }>({ checked: false, checking: false });
  
  const [logs, setLogs] = useState<LogEntry[]>([]);
  const [showLogs, setShowLogs] = useState(false);
  const [filter, setFilter] = useState<LogLevel | null>(null);
  const [selectedLog, setSelectedLog] = useState<LogEntry | null>(null);
  const diagnosticService = useDiagnostic();

  const checkHealth = async () => {
    setHealth(prev => ({ ...prev, checking: true }));
    
    const result = await diagnostic.checkHealth();
    
    setHealth({
      checked: true,
      healthy: result.healthy,
      message: result.message,
      latency: result.latency,
      checking: false
    });
    
    // Update logs
    refreshLogs();
  };

  const refreshLogs = () => {
    const allLogs = diagnosticService.getLogs(filter ? { level: filter } : undefined);
    setLogs(allLogs.slice(-20)); // Show last 20 logs
  };

  const clearLogs = () => {
    diagnosticService.clearLogs();
    refreshLogs();
    setSelectedLog(null);
  };

  useEffect(() => {
    // Check health on mount
    checkHealth();
    
    // Set up periodic health check
    const interval = setInterval(checkHealth, 30000);
    
    // Set up log refresh
    const logInterval = setInterval(refreshLogs, 2000);
    
    return () => {
      clearInterval(interval);
      clearInterval(logInterval);
    };
  }, [filter]);

  const getStatusColor = (): BadgeProps['status'] => {
    if (!health.checked) return 'default';
    return health.healthy ? 'success' : 'error';
  };

  const getStatusIcon = () => {
    if (health.checking) return <SyncOutlined spin />;
    if (!health.checked) return null;
    return health.healthy ? <CheckCircleOutlined /> : <ExclamationCircleOutlined />;
  };

  const getLogSummary = (log: LogEntry) => {
    if (log.request && log.response) {
      return `${log.request.method} ${log.request.url} → ${log.response.status} (${log.response.latency}ms)`;
    }
    if (log.request) {
      return `${log.request.method} ${log.request.url} → ...`;
    }
    if (log.error) {
      return `Error: ${log.error.message}`;
    }
    return log.message;
  };

  return (
    <Card 
      size="small" 
      title={
        <Space>
          <span>系统状态</span>
          <Badge 
            status={getStatusColor()} 
            text={
              <Space>
                {getStatusIcon()}
                <span>
                  {!health.checked ? '检查中...' : health.healthy ? '正常' : '异常'}
                </span>
              </Space>
            }
          />
        </Space>
      }
      extra={
        <Space>
          <Button 
            type="link" 
            size="small" 
            icon={<DownloadOutlined />}
            onClick={() => diagnostic.downloadLogs()}
          >
            下载日志
          </Button>
          <Button 
            type="link" 
            size="small" 
            onClick={checkHealth}
            loading={health.checking}
          >
            刷新
          </Button>
        </Space>
      }
      style={{ marginBottom: 16 }}
    >
      {health.checked && !health.healthy && (
        <Alert
          message="后端连接异常"
          description={health.message}
          type="error"
          showIcon
          style={{ marginBottom: 12 }}
          action={
            <Button size="small" type="primary" onClick={checkHealth}>
              重试
            </Button>
          }
        />
      )}
      
      <Space direction="vertical" style={{ width: '100%' }}>
        <div style={{ display: 'flex', justifyContent: 'space-between' }}>
          <Text type="secondary">后端服务:</Text>
          <Text>{health.message || '检查中...'}</Text>
        </div>
        
        {health.latency && (
          <div style={{ display: 'flex', justifyContent: 'space-between' }}>
            <Text type="secondary">响应时间:</Text>
            <Tag color={health.latency < 100 ? 'success' : health.latency < 500 ? 'warning' : 'error'}>
              {health.latency}ms
            </Tag>
          </div>
        )}
        
        <Button 
          type="link" 
          size="small" 
          onClick={() => setShowLogs(!showLogs)}
          style={{ padding: 0 }}
        >
          {showLogs ? '隐藏日志' : `查看日志 (${logs.length})`}
        </Button>
        
        {showLogs && (
          <>
            <Space style={{ marginBottom: 8 }}>
              <Text type="secondary" style={{ fontSize: 12 }}>筛选:</Text>
              {(['debug', 'info', 'warn', 'error'] as LogLevel[]).map(level => (
                <Tag
                  key={level}
                  color={filter === level ? 'blue' : 'default'}
                  style={{ cursor: 'pointer', fontSize: 11 }}
                  onClick={() => setFilter(filter === level ? null : level)}
                >
                  {level}
                </Tag>
              ))}
              <Button 
                size="small" 
                icon={<ClearOutlined />} 
                onClick={clearLogs}
                danger
                style={{ marginLeft: 'auto' }}
              >
                清空
              </Button>
            </Space>
            
            <List
              size="small"
              dataSource={logs}
              style={{ 
                maxHeight: 300, 
                overflow: 'auto',
                background: '#f5f5f5',
                padding: '8px',
                borderRadius: '4px'
              }}
              renderItem={(log: LogEntry) => (
                <List.Item 
                  style={{ 
                    padding: '8px 12px', 
                    border: 'none',
                    backgroundColor: selectedLog?.timestamp === log.timestamp ? '#e6f7ff' : 'transparent',
                    borderRadius: 4,
                    cursor: 'pointer'
                  }}
                  onClick={() => setSelectedLog(selectedLog?.timestamp === log.timestamp ? null : log)}
                >
                  <div style={{ fontSize: 12, width: '100%' }}>
                    <div style={{ display: 'flex', alignItems: 'center', gap: 8 }}>
                      <Tag 
                        color={
                          log.level === 'error' ? 'red' : 
                          log.level === 'warn' ? 'orange' : 
                          log.level === 'debug' ? 'default' : 'blue'
                        }
                        style={{ fontSize: 10, minWidth: 50, textAlign: 'center' }}
                      >
                        {log.level.toUpperCase()}
                      </Tag>
                      
                      {log.requestId && (
                        <Tooltip title={`Request ID: ${log.requestId}`}>
                          <CodeOutlined style={{ fontSize: 10, color: '#999' }} />
                        </Tooltip>
                      )}
                      
                      <Text type="secondary" style={{ fontSize: 11 }}>
                        {new Date(log.timestamp).toLocaleTimeString()}
                      </Text>
                    </div>
                    
                    <div style={{ marginLeft: 0, marginTop: 4 }}>
                      <Text strong style={{ fontSize: 11 }}>[{log.component}]</Text>
                      <Text style={{ fontSize: 12, marginLeft: 4 }}>{getLogSummary(log)}</Text>
                    </div>
                    
                    {/* Show request/response preview */}
                    {selectedLog?.timestamp === log.timestamp && (
                      <div style={{ marginTop: 8, padding: 8, background: '#fff', borderRadius: 4 }}>
                        <Collapse ghost size="small">
                          {log.request && (
                            <Panel 
                              header={<Text strong style={{ fontSize: 11 }}>请求详情</Text>} 
                              key="request"
                            >
                              <Paragraph style={{ fontSize: 11, margin: 0 }}>
                                <pre style={{ margin: 0, whiteSpace: 'pre-wrap', wordBreak: 'break-all' }}>
                                  {JSON.stringify(log.request, null, 2)}
                                </pre>
                              </Paragraph>
                            </Panel>
                          )}
                          
                          {log.response && (
                            <Panel 
                              header={<Text strong style={{ fontSize: 11 }}>响应详情</Text>} 
                              key="response"
                            >
                              <Paragraph style={{ fontSize: 11, margin: 0 }}>
                                <pre style={{ margin: 0, whiteSpace: 'pre-wrap', wordBreak: 'break-all' }}>
                                  {JSON.stringify(log.response, null, 2)}
                                </pre>
                              </Paragraph>
                            </Panel>
                          )}
                          
                          {log.error && (
                            <Panel 
                              header={<Text strong style={{ fontSize: 11, color: '#ff4d4f' }}>错误详情</Text>} 
                              key="error"
                            >
                              <Paragraph style={{ fontSize: 11, margin: 0 }}>
                                <pre style={{ margin: 0, color: '#ff4d4f', whiteSpace: 'pre-wrap' }}>
                                  {JSON.stringify(log.error, null, 2)}
                                </pre>
                              </Paragraph>
                            </Panel>
                          )}
                          
                          {log.data && (
                            <Panel 
                              header={<Text strong style={{ fontSize: 11 }}>附加数据</Text>} 
                              key="data"
                            >
                              <Paragraph style={{ fontSize: 11, margin: 0 }}>
                                <pre style={{ margin: 0, whiteSpace: 'pre-wrap', wordBreak: 'break-all' }}>
                                  {JSON.stringify(log.data, null, 2)}
                                </pre>
                              </Paragraph>
                            </Panel>
                          )}
                        </Collapse>
                      </div>
                    )}
                  </div>
                </List.Item>
              )}
            />
          </>
        )}
      </Space>
    </Card>
  );
}
