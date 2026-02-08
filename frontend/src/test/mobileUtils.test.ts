// TRACE: GOAL-MOBILE-001 | VS-MOBILE-001 | AC-MOBILE-001,AC-MOBILE-003
import { buildFollowUpContent, buildWatermarkText, formatCoords, isLowConfidence } from '../utils/mobileUtils';

describe('mobileUtils', () => {
  it('formats coordinates', () => {
    expect(formatCoords(31.1234567, 121.9876543)).toBe('31.123457, 121.987654');
  });

  it('builds watermark text', () => {
    const text = buildWatermarkText('上海市浦东新区', '2026-02-08T09:00:00Z');
    expect(text).toContain('上海市浦东新区');
  });

  it('builds follow-up content JSON', () => {
    const content = buildFollowUpContent({ type: 'check_in', note: '签到' });
    const parsed = JSON.parse(content);
    expect(parsed.type).toBe('check_in');
    expect(parsed.note).toBe('签到');
  });

  it('detects low confidence', () => {
    expect(isLowConfidence(0.5)).toBe(true);
    expect(isLowConfidence(0.9)).toBe(false);
  });
});
