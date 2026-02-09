import { describe, it, expect } from 'vitest'
import { render, screen } from '@testing-library/react'
import Progress from '../pages/progress/Progress'

// TRACE: WS04-PROGRESS-TEST
// GOAL: Ensure progress page renders dynamic totals

describe('Progress page', () => {
  it('renders module and test summaries from current data', () => {
    render(<Progress />)

    expect(screen.getByRole('heading', { name: /CRM/ })).toBeInTheDocument()
    const eightOfNine = screen.getAllByText(/8\/9/)
    expect(eightOfNine.length).toBeGreaterThanOrEqual(2)
    const testTotals = screen.getAllByText(/259 tests/)
    expect(testTotals.length).toBeGreaterThanOrEqual(2)
    expect(screen.getByText(/245\/245/)).toBeInTheDocument()

    expect(screen.getByText(/8\/8/)).toBeInTheDocument()
    expect(screen.getByText(/6\/6/)).toBeInTheDocument()

    expect(screen.getByText('WS04')).toBeInTheDocument()
    expect(screen.getByText('VS-RISK')).toBeInTheDocument()
  })
})
