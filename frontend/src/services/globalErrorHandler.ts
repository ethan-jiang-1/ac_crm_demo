// TRACE: FE-ERR-001

import { diagnostic } from './diagnostic';

let initialized = false;

export function setupGlobalErrorHandlers() {
  if (initialized || typeof window === 'undefined') return;
  initialized = true;

  window.addEventListener('error', (event) => {
    const error = event.error as Error | undefined;
    const message = typeof event.message === 'string'
      ? event.message
      : error?.message || 'Unknown error';
    const code = event.filename
      ? `${event.filename}:${event.lineno ?? 0}:${event.colno ?? 0}`
      : undefined;

    diagnostic.log('Global', message, 'error', {
      error: {
        name: error?.name || 'Error',
        message,
        stack: error?.stack,
        code,
      },
    });
  });

  window.addEventListener('unhandledrejection', (event) => {
    const reason = event.reason as Error | string | undefined;
    const message = typeof reason === 'string'
      ? reason
      : reason?.message || 'Unhandled promise rejection';

    diagnostic.log('Global', `Unhandled Promise: ${message}`, 'error', {
      error: {
        name: typeof reason === 'string' ? 'UnhandledRejection' : (reason?.name || 'UnhandledRejection'),
        message,
        stack: typeof reason === 'string' ? undefined : reason?.stack,
      },
    });
  });
}
