import { describe, it, expect, beforeEach, vi } from 'vitest'
import { render, screen } from '@testing-library/react'
import { QueryClient, QueryClientProvider } from '@tanstack/react-query'
import type { ReactElement } from 'react'
import RiskDashboard from '../pages/risk/RiskDashboard'

// TRACE: WS05-RISK-TEST
// GOAL: Validate risk dashboard KPI + table render paths

const mockRiskApi = vi.hoisted(() => ({
  getHealthSummary: vi.fn(),
  getAlertDashboard: vi.fn(),
  getAlerts: vi.fn(),
  getAtRisk: vi.fn(),
  runDetection: vi.fn(),
  acknowledgeAlert: vi.fn(),
  resolveAlert: vi.fn(),
}))

vi.mock('../services/api', () => ({
  riskApi: mockRiskApi,
}))

describe('RiskDashboard', () => {
  const renderWithClient = (ui: ReactElement) => {
    const queryClient = new QueryClient({
      defaultOptions: {
        queries: { retry: false },
      },
    })
    return render(
      <QueryClientProvider client={queryClient}>{ui}</QueryClientProvider>
    )
  }

  beforeEach(() => {
    vi.clearAllMocks()
    mockRiskApi.getHealthSummary.mockResolvedValue({
      data: {
        average_score: 82.5,
        distribution: {
          healthy: 4,
          attention: 2,
          risk: 1,
          high_risk: 1,
        },
      },
    })
    mockRiskApi.getAlertDashboard.mockResolvedValue({
      data: {
        by_status: { active: 3 },
        by_level: { high: 2, medium: 1, low: 5 },
        recent_24h: 1,
      },
    })
    mockRiskApi.getAlerts.mockResolvedValue({
      data: {
        items: [
          {
            id: 'alert-1',
            title: 'Overdue payment',
            alert_level: 'high',
            status: 'active',
            customer_id: 'C-100',
            created_at: '2026-02-08T00:00:00Z',
          },
        ],
      },
    })
    mockRiskApi.getAtRisk.mockResolvedValue({
      data: {
        items: [
          {
            id: 'risk-1',
            customer_id: 'C-200',
            overall_score: 45,
            health_level: 'risk',
            score_change: -3.2,
          },
        ],
      },
    })
  })

  it('renders KPIs and table rows from API data', async () => {
    renderWithClient(<RiskDashboard />)

    expect(await screen.findByText('Overdue payment')).toBeInTheDocument()
    expect(screen.getByText('C-100')).toBeInTheDocument()
    expect(screen.getByText('C-200')).toBeInTheDocument()

    const activeStat = screen.getByText('活跃预警').closest('.ant-statistic')
    expect(activeStat).toHaveTextContent('3')

    const highStat = screen.getByText('高风险预警').closest('.ant-statistic')
    expect(highStat).toHaveTextContent('2')

    const recentStat = screen.getByText('近24h新增').closest('.ant-statistic')
    expect(recentStat).toHaveTextContent('1')

    const avgStat = screen.getByText('平均健康分').closest('.ant-statistic')
    expect(avgStat).toHaveTextContent('82.5')
  })
})
