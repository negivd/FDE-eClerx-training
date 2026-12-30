import { render, screen } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import { awaitingCase } from '../test/fixtures'
import { ApprovalPanel } from './ApprovalPanel'

const proposal = awaitingCase.proposal!

describe('ApprovalPanel', () => {
  it('approves the draft unchanged', async () => {
    const onDecide = vi.fn()
    render(<ApprovalPanel proposal={proposal} onDecide={onDecide} />)
    expect(screen.getByText(/four-eyes/i)).toBeInTheDocument()

    await userEvent.setup().click(screen.getByRole('button', { name: 'Approve' }))
    expect(onDecide).toHaveBeenCalledWith({ action: 'approve' })
  })

  it('sends an edit decision with the edited text', async () => {
    const onDecide = vi.fn()
    const user = userEvent.setup()
    render(<ApprovalPanel proposal={proposal} onDecide={onDecide} />)

    const message = screen.getByLabelText(/message/i)
    await user.clear(message)
    await user.type(message, 'Edited text')
    await user.click(screen.getByRole('button', { name: /approve with edits/i }))
    expect(onDecide).toHaveBeenCalledWith({ action: 'edit', edited_body: 'Edited text' })
  })

  it('rejects', async () => {
    const onDecide = vi.fn()
    render(<ApprovalPanel proposal={proposal} onDecide={onDecide} />)
    await userEvent.setup().click(screen.getByRole('button', { name: /reject/i }))
    expect(onDecide).toHaveBeenCalledWith({ action: 'reject' })
  })
})
