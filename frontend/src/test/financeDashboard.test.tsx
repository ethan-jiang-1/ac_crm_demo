import { describe, it, expect, beforeEach, vi } from 'vitest'
import { render, screen } from '@testing-library/react'
import { QueryClient, QueryClientProvider } from '@tanstack/react-query'
import type { ReactElement } from 'react'
import FinanceDashboard from '../pages/finance/FinanceDashboard'

// TRACE: WS07-FIN-TEST
// GOAL: Validate finance dashboard KPI + table render paths

const mockFinanceApi = vi.hoisted(() => ({
  getReceivablesAging: vi.fn(),
  getCollectionTasks: vi.fn(),
  getCollectionDashboard: vi.fn(),
  getPlanVsActual: vi.fn(),
}))

vi.mock('../services/api', () => ({
  financeApi: mockFinanceApi,
}))

describe('FinanceDashboard', () => {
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
    mockFinanceApi.getReceivablesAging.mockResolvedValue({
      data: {
        total_receivable: 120,
        overdue_amount: 30,
        buckets: [
          { label: '0-30天', amount: 60, count: 2 },
          { label: '31-60天', amount: 60, count: 1 },
        ],
      },
    })
    mockFinanceApi.getCollectionTasks.mockResolvedValue({
      data: {
        items: [
          {
            id: 'task-1',
            customer_name: '华东科技',
            amount: 5000,
            priority: 'high',
            status: 'pending',
            due_date: '2026-02-08T00:00:00Z',
            assigned_to_name: '王五',
          },
        ],
      },
    })
    mockFinanceApi.getCollectionDashboard.mockResolvedValue({
      data: {
        total_tasks: 1,
        collection_rate: 68,
      },
    })
    mockFinanceApi.getPlanVsActual.mockResolvedValue({
      data: {
        collection_rate: 75,
      },
    })
  })

  it('renders KPIs and table rows from API data', async () => {
    renderWithClient(<FinanceDashboard />)

    expect(await screen.findByText('华东科技')).toBeInTheDocument()
    expect(screen.getByText('王五')).toBeInTheDocument()

    const totalStat = screen.getByText('应收总额').closest('.ant-statistic')
    expect(totalStat).toHaveTextContent('120')

    const overdueStat = screen.getByText('逾期金额').closest('.ant-statistic')
    expect(overdueStat).toHaveTextContent('30')

    const taskTitle = screen.getAllByText('催收任务')
      .find((el) => el.classList.contains('ant-statistic-title'))
    expect(taskTitle).toBeTruthy()
    const taskStat = taskTitle?.closest('.ant-statistic')
    expect(taskStat).toHaveTextContent('1')

    const rateStat = screen.getByText('回款率').closest('.ant-statistic')
    expect(rateStat).toHaveTextContent('75')
  })
})
