// GOAL/TRACE: GOAL-MOBILE-001 | VS-MOBILE-001 | US-MOBILE-001 | SC-MOBILE-001

export type LocationSnapshot = {
  latitude?: number | null;
  longitude?: number | null;
  address?: string;
  accuracy?: number | null;
  captured_at: string;
};

export type MobileFollowUpPayload = {
  type: string;
  note?: string;
  location?: LocationSnapshot;
  image?: string;
  transcript?: string;
  confidence?: number;
  low_confidence?: boolean;
};

export const formatCoords = (latitude?: number | null, longitude?: number | null) => {
  if (latitude == null || longitude == null) {
    return '';
  }
  return `${latitude.toFixed(6)}, ${longitude.toFixed(6)}`;
};

export const buildWatermarkText = (address?: string, capturedAt?: string) => {
  const timeLabel = capturedAt ? new Date(capturedAt).toLocaleString('zh-CN') : '';
  return [address, timeLabel].filter(Boolean).join(' | ');
};

export const isLowConfidence = (confidence?: number, threshold = 0.8) => {
  if (confidence == null) {
    return false;
  }
  return confidence < threshold;
};

export const buildFollowUpContent = (payload: MobileFollowUpPayload) => {
  return JSON.stringify(payload);
};
