// TRACE: FE-MODERN-001

export const unwrapApi = <T,>(payload: unknown): T => {
  if (payload && typeof payload === 'object' && 'data' in payload) {
    const outer = payload as { data?: unknown };
    if (outer.data && typeof outer.data === 'object' && 'data' in outer.data) {
      return (outer.data as { data: T }).data;
    }
    return outer.data as T;
  }
  return payload as T;
};
