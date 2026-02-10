// TRACE: FE-ERR-001

interface ReportEntry {
  timestamp: string;
  level: 'warn' | 'error';
  component: string;
  message: string;
  request_id?: string;
  url: string;
  user_agent: string;
  user_id?: string;
  error_name?: string;
  error_message?: string;
  error_stack?: string;
}

type ReportInput = Omit<ReportEntry, 'url' | 'user_agent' | 'user_id'>;

class ErrorReporter {
  private buffer: ReportEntry[] = [];
  private readonly MAX_BUFFER = 50;
  private readonly FLUSH_INTERVAL = 10_000;
  private readonly FLUSH_THRESHOLD = 5;
  private readonly ENDPOINT = '/api/v1/logs/frontend';
  private readonly DEDUP_WINDOW = 60_000;
  private recentErrors = new Map<string, number>();
  private timer: ReturnType<typeof setInterval> | null = null;
  private visibilityHandler = () => {
    if (document.visibilityState === 'hidden') {
      this.flush();
    }
  };

  start() {
    if (this.timer) return;
    this.timer = setInterval(() => this.flush(), this.FLUSH_INTERVAL);
    if (typeof document !== 'undefined') {
      document.addEventListener('visibilitychange', this.visibilityHandler);
    }
  }

  stop() {
    if (this.timer) {
      clearInterval(this.timer);
      this.timer = null;
    }
    if (typeof document !== 'undefined') {
      document.removeEventListener('visibilitychange', this.visibilityHandler);
    }
    this.flush();
  }

  report(entry: ReportInput) {
    const now = Date.now();
    const dedupeKey = `${entry.component}:${entry.message}`;
    const lastTime = this.recentErrors.get(dedupeKey);
    if (lastTime && now - lastTime < this.DEDUP_WINDOW) {
      return;
    }
    this.recentErrors.set(dedupeKey, now);

    if (this.recentErrors.size > 200) {
      for (const [key, time] of this.recentErrors) {
        if (now - time > this.DEDUP_WINDOW) this.recentErrors.delete(key);
      }
    }

    const fullEntry: ReportEntry = {
      ...entry,
      url: typeof window !== 'undefined' ? window.location.href : '',
      user_agent: typeof navigator !== 'undefined' ? navigator.userAgent : '',
      user_id: this.getUserId(),
    };

    this.buffer.push(fullEntry);

    if (this.buffer.length > this.MAX_BUFFER) {
      this.buffer = this.buffer.slice(-this.MAX_BUFFER);
    }

    if (this.buffer.length >= this.FLUSH_THRESHOLD) {
      this.flush();
    }
  }

  private flush() {
    if (this.buffer.length === 0) return;

    const batch = this.buffer.splice(0);
    const payload = JSON.stringify({ logs: batch });

    if (typeof navigator !== 'undefined' && 'sendBeacon' in navigator) {
      const blob = new Blob([payload], { type: 'application/json' });
      const sent = navigator.sendBeacon(this.ENDPOINT, blob);
      if (!sent) {
        this.fetchFallback(payload);
      }
    } else {
      this.fetchFallback(payload);
    }
  }

  private fetchFallback(payload: string) {
    try {
      fetch(this.ENDPOINT, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: payload,
        keepalive: true,
      }).catch(() => {});
    } catch {
      // silent
    }
  }

  private getUserId(): string | undefined {
    try {
      const info = localStorage.getItem('userInfo');
      if (info) {
        const parsed = JSON.parse(info);
        return parsed.id?.toString();
      }
    } catch {
      // ignore
    }
    return undefined;
  }
}

export const errorReporter = new ErrorReporter();
