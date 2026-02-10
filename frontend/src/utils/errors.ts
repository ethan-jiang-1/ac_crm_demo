// TRACE: FE-MODERN-001

interface ErrorResponseShape {
  response?: {
    data?: {
      detail?: string;
      message?: string;
    };
    status?: number;
  };
  message?: string;
}

export const getErrorMessage = (error: unknown, fallback = '请求失败') => {
  if (!error) return fallback;
  if (typeof error === 'string') return error;
  const err = error as ErrorResponseShape;
  return err.response?.data?.detail
    || err.response?.data?.message
    || err.message
    || fallback;
};
