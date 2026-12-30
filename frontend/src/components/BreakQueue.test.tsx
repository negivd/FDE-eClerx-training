import { render, screen } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import { sampleBreak } from '../test/fixtures'
import { BreakQueue } from './BreakQueue'

describe('BreakQueue', () => {
  it('shows an empty state', () => {
    render(<BreakQueue breaks={[]} selectedId={null} onSelect={vi.fn()} />)
    expect(screen.getByText(/no open breaks/i)).toBeInTheDocument()
  })

  it('renders breaks and reports the selected one', async () => {
    const onSelect = vi.fn()
    render(<BreakQueue breaks={[sampleBreak]} selectedId={null} onSelect={onSelect} />)
    expect(screen.getByText('T-1001')).toBeInTheDocument()
    expect(screen.getByText('new')).toBeInTheDocument()

    await userEvent.setup().click(screen.getByRole('button', { name: 'BRK-0001' }))
    expect(onSelect).toHaveBeenCalledWith('BRK-0001')
  })
})
