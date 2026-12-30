import { render, screen } from '@testing-library/react'
import { awaitingCase, newCase } from '../test/fixtures'
import { BreakDetail } from './BreakDetail'

describe('BreakDetail', () => {
  it('offers triage for a new break', () => {
    render(<BreakDetail caseView={newCase} onTriage={vi.fn()} />)
    expect(screen.getByRole('button', { name: /run copilot triage/i })).toBeInTheDocument()
  })

  it('shows triage, citations and tools once triaged', () => {
    render(<BreakDetail caseView={awaitingCase} onTriage={vi.fn()} />)
    expect(screen.getByText('ssi mismatch')).toBeInTheDocument()
    expect(screen.getByText(/confidence 85%/)).toBeInTheDocument()
    expect(screen.getByText('SOP-001 / Steps')).toBeInTheDocument()
    expect(screen.getByText(/tools used: get_trade, get_ssi/i)).toBeInTheDocument()
    expect(screen.queryByRole('button', { name: /run copilot triage/i })).not.toBeInTheDocument()
  })

  it('explains an escalation', () => {
    render(
      <BreakDetail
        caseView={{ ...awaitingCase, status: 'escalated', escalation_reason: 'low confidence' }}
        onTriage={vi.fn()}
      />,
    )
    expect(screen.getByRole('status')).toHaveTextContent(/low confidence/)
  })
})
