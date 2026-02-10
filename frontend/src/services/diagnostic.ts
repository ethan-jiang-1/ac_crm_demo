/**
 * Enhanced Frontend Diagnostic & Logging Service
 * 
 * Provides detailed logging of all API requests and responses.
 */
import { errorReporter } from './errorReporter';

const getApiBase = () =>
  localStorage.getItem('apiBaseOverride')
  || import.meta.env.VITE_API_BASE
  || import.meta.env.VITE_API_URL
  || '/api/v1';

export type LogLevel = 'debug' | 'info' | 'warn' | 'error';

export interface LogEntry {
  timestamp: string;
  level: LogLevel;
  component: string;
  message: string;
  requestId?: string;
  request?: {
    method: string;
    url: string;
    headers?: Record<string, string>;
    body?: any;
    params?: any;
  };
  response?: {
    status: number;
    statusText: string;
    headers?: Record<string, string>;
    body?: any;
    latency: number;
  };
  error?: {
    name: string;
    message: string;
    stack?: string;
    code?: string;
  };
  context?: {
    userAgent: string;
    url: string;
    timestamp: string;
  };
  data?: any;
  latency?: number;
}

class DiagnosticService {
  private logs: LogEntry[] = [];
  private maxLogs = 200;
  private readonly STORAGE_KEY = 'crm_frontend_logs';
  private requestCounter = 0;
  
  constructor() {
    this.loadLogs();
    this.log('Diagnostic', 'Frontend diagnostic service initialized', 'info');
    this.logSystemInfo();
  }

  private logSystemInfo() {
    this.log('System', 'Environment information', 'info', {
      context: {
        userAgent: navigator.userAgent,
        url: window.location.href,
        timestamp: new Date().toISOString()
      }
    });
    this.log('System', `API Base URL: ${getApiBase()}`, 'debug');
  }

  private loadLogs() {
    try {
      const stored = localStorage.getItem(this.STORAGE_KEY);
      if (stored) {
        this.logs = JSON.parse(stored);
      }
    } catch (e) {
      console.warn('Failed to load logs from localStorage:', e);
    }
  }

  private saveLogs() {
    try {
      localStorage.setItem(this.STORAGE_KEY, JSON.stringify(this.logs.slice(-100)));
    } catch (e) {
      console.warn('Failed to save logs to localStorage:', e);
    }
  }

  /**
   * Generate unique request ID
   */
  private generateRequestId(): string {
    this.requestCounter++;
    return `req-${Date.now()}-${this.requestCounter}`;
  }

  /**
   * Log a message
   */
  log(component: string, message: string, level: LogLevel = 'info', extra?: Partial<LogEntry>) {
    const entry: LogEntry = {
      timestamp: new Date().toISOString(),
      level,
      component,
      message,
      ...extra
    };
    
    this.logs.push(entry);
    
    if (this.logs.length > this.maxLogs) {
      this.logs.shift();
    }
    
    this.saveLogs();
    
    // Console output
    const styles: Record<string, string> = {
      debug: 'color: #999',
      info: 'color: #1890ff',
      warn: 'color: #faad14',
      error: 'color: #ff4d4f; font-weight: bold'
    };
    
    const time = new Date().toLocaleTimeString();
    const reqId = entry.requestId ? ` [${entry.requestId}]` : '';
    console.log(
      `%c[${time}]${reqId} [${level.toUpperCase()}] [${component}] ${message}`,
      styles[level]
    );
    
    if (entry.request) {
      console.log('Request:', entry.request);
    }
    if (entry.response) {
      console.log('Response:', entry.response);
    }
    if (entry.error) {
      console.error('Error:', entry.error);
    }

    if (level === 'warn' || level === 'error') {
      try {
        errorReporter.report({
          timestamp: entry.timestamp,
          level,
          component,
          message,
          request_id: entry.requestId,
          error_name: entry.error?.name,
          error_message: entry.error?.message,
          error_stack: entry.error?.stack,
        });
      } catch {
        // silent
      }
    }
    
    return entry;
  }

  /**
   * Log API request
   */
  logRequest(method: string, url: string, body?: any, params?: any): string {
    const requestId = this.generateRequestId();
    
    this.log('API', `${method} ${url}`, 'debug', {
      requestId,
      request: {
        method,
        url,
        body: body ? this.sanitizeBody(body) : undefined,
        params
      }
    });
    
    return requestId;
  }

  /**
   * Log API response
   */
  logResponse(requestId: string, status: number, statusText: string, body: any, latency: number) {
    const level = status >= 400 ? 'error' : status >= 300 ? 'warn' : 'debug';
    
    this.log('API', `Response ${status} ${statusText} (${latency}ms)`, level, {
      requestId,
      response: {
        status,
        statusText,
        body: this.truncateBody(body),
        latency
      }
    });
  }

  /**
   * Log API error
   */
  logError(requestId: string, error: any) {
    const errorInfo = {
      name: error.name || 'Error',
      message: error.message || String(error),
      stack: error.stack,
      code: error.code
    };
    
    this.log('API', `Error: ${errorInfo.message}`, 'error', {
      requestId,
      error: errorInfo
    });
  }

  /**
   * Sanitize request body (remove sensitive data)
   */
  private sanitizeBody(body: any): any {
    if (!body || typeof body !== 'object') return body;
    
    const sensitive = ['password', 'token', 'secret', 'authorization'];
    const sanitized = { ...body };
    
    for (const key of Object.keys(sanitized)) {
      if (sensitive.some(s => key.toLowerCase().includes(s))) {
        sanitized[key] = '***REDACTED***';
      }
    }
    
    return sanitized;
  }

  /**
   * Truncate large response bodies
   */
  private truncateBody(body: any, maxLength: number = 1000): any {
    if (!body) return body;
    
    const str = JSON.stringify(body);
    if (str.length > maxLength) {
      return `[Truncated ${str.length} chars]: ${str.substring(0, maxLength)}...`;
    }
    return body;
  }

  /**
   * Check backend health
   */
  async checkHealth(): Promise<{
    healthy: boolean;
    latency: number;
    message: string;
    details?: any;
  }> {
    const startTime = performance.now();
    const requestId = this.generateRequestId();
    
    try {
      const apiBase = getApiBase();
      this.log('HealthCheck', `Checking backend health via ${apiBase}...`, 'debug', { requestId });
      
      const response = await fetch(`${apiBase}/health`, {
        method: 'GET',
        headers: { 'Accept': 'application/json' },
        signal: AbortSignal.timeout(5000)
      });
      
      const latency = Math.round(performance.now() - startTime);
      const data = await response.json().catch(() => null);
      
      this.logResponse(requestId, response.status, response.statusText, data, latency);
      
      if (!response.ok) {
        const error = `Backend returned ${response.status}`;
        this.log('HealthCheck', error, 'error', { requestId });
        return {
          healthy: false,
          latency,
          message: error
        };
      }
      
      this.log('HealthCheck', `Backend is healthy (${latency}ms)`, 'info', { 
      requestId,
      context: {
        userAgent: navigator.userAgent,
        url: window.location.href,
        timestamp: new Date().toISOString()
      }
    });
      
      return {
        healthy: true,
        latency,
        message: `Backend connected (${latency}ms)`,
        details: data
      };
      
    } catch (error: any) {
      const latency = Math.round(performance.now() - startTime);
      const apiBase = getApiBase();
      const isLocalBase = apiBase.startsWith('http://localhost')
        || apiBase.startsWith('http://127.0.0.1')
        || apiBase.startsWith('http://0.0.0.0');

      if (isLocalBase) {
        try {
          const fallbackStart = performance.now();
          const fallback = await fetch('/api/v1/health', {
            method: 'GET',
            headers: { 'Accept': 'application/json' },
            signal: AbortSignal.timeout(5000)
          });
          const fallbackLatency = Math.round(performance.now() - fallbackStart);
          const fallbackData = await fallback.json().catch(() => null);

          if (fallback.ok) {
            localStorage.setItem('apiBaseOverride', '/api/v1');
            this.log('HealthCheck', 'API base override applied: /api/v1', 'warn', {
              requestId,
              latency: fallbackLatency,
              data: fallbackData
            });
            return {
              healthy: true,
              latency: fallbackLatency,
              message: 'Backend connected via proxy (/api/v1)',
              details: fallbackData
            };
          }
        } catch (fallbackError: any) {
          this.log('HealthCheck', `Fallback proxy failed: ${fallbackError.message}`, 'error', { requestId });
        }
      }

      const message = error.name === 'TimeoutError'
        ? 'Backend connection timeout (5s)'
        : `Backend unreachable: ${error.message}`;
      
      this.logError(requestId, error);
      this.log('HealthCheck', message, 'error', { requestId, latency });
      
      return {
        healthy: false,
        latency,
        message
      };
    }
  }

  /**
   * Get all logs
   */
  getLogs(filter?: { level?: LogLevel; component?: string }): LogEntry[] {
    let filtered = [...this.logs];
    
    if (filter?.level) {
      filtered = filtered.filter(l => l.level === filter.level);
    }
    
    if (filter?.component) {
      filtered = filtered.filter(l => l.component === filter.component);
    }
    
    return filtered;
  }

  /**
   * Clear logs
   */
  clearLogs() {
    this.logs = [];
    localStorage.removeItem(this.STORAGE_KEY);
    this.log('Diagnostic', 'Logs cleared', 'debug');
  }

  /**
   * Export logs as JSON
   */
  exportLogs(): string {
    const exportData = {
      exportTime: new Date().toISOString(),
      userAgent: navigator.userAgent,
      url: window.location.href,
      logCount: this.logs.length,
      logs: this.logs
    };
    return JSON.stringify(exportData, null, 2);
  }

  /**
   * Download logs as file
   */
  downloadLogs() {
    const data = this.exportLogs();
    const blob = new Blob([data], { type: 'application/json' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `crm-frontend-logs-${new Date().toISOString().split('T')[0]}.json`;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
    
    this.log('Diagnostic', 'Logs downloaded', 'info');
  }
}

// Singleton instance
export const diagnostic = new DiagnosticService();

export function useDiagnostic() {
  return diagnostic;
}

/**
 * Enhanced API request wrapper with detailed logging
 */
export async function apiRequest(
  url: string,
  options: RequestInit = {}
): Promise<Response> {
  const method = options.method || 'GET';
  const base = localStorage.getItem('apiBaseOverride') || import.meta.env.VITE_API_BASE || '/api/v1';
  const fullUrl = url.startsWith('http') ? url : `${base}${url}`;
  
  // Log request
  const requestId = diagnostic.logRequest(
    method,
    url,
    options.body,
    undefined
  );
  
  const startTime = performance.now();
  
  try {
    const response = await fetch(fullUrl, options);
    const latency = Math.round(performance.now() - startTime);
    
    // Clone response for logging (response body can only be read once)
    const clonedResponse = response.clone();
    let responseBody;
    try {
      responseBody = await clonedResponse.json();
    } catch {
      responseBody = await clonedResponse.text();
    }
    
    // Log response
    diagnostic.logResponse(
      requestId,
      response.status,
      response.statusText,
      responseBody,
      latency
    );
    
    return response;
    
  } catch (error: any) {
    diagnostic.logError(requestId, error);
    throw error;
  }
}
