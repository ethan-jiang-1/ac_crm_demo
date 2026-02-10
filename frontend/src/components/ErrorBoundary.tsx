// TRACE: FE-ERR-001

import { Component } from 'react';
import type { ReactNode, ErrorInfo } from 'react';
import { Button, Result } from 'antd';
import { diagnostic } from '@/services/diagnostic';

interface Props {
  children: ReactNode;
}

interface State {
  hasError: boolean;
  error?: Error;
}

export default class ErrorBoundary extends Component<Props, State> {
  state: State = { hasError: false };

  static getDerivedStateFromError(error: Error): State {
    return { hasError: true, error };
  }

  componentDidCatch(error: Error, info: ErrorInfo) {
    diagnostic.log('ErrorBoundary', `Component crashed: ${error.message}`, 'error', {
      error: {
        name: error.name,
        message: error.message,
        stack: info.componentStack || error.stack,
      },
    });
  }

  render() {
    if (this.state.hasError) {
      return (
        <Result
          status="error"
          title="页面出错了"
          subTitle={this.state.error?.message}
          extra={(
            <Button
              type="primary"
              onClick={() => {
                this.setState({ hasError: false });
                window.location.reload();
              }}
            >
              刷新页面
            </Button>
          )}
        />
      );
    }
    return this.props.children;
  }
}
