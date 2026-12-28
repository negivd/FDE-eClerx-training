import { render, screen } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import { CustomerForm } from './CustomerForm'

describe('CustomerForm', () => {
  it('submits entered values and resets', async () => {
    const onSubmit = vi.fn()
    const user = userEvent.setup()
    render(<CustomerForm onSubmit={onSubmit} />)

    await user.type(screen.getByLabelText(/full name/i), 'Jane Doe')
    await user.type(screen.getByLabelText(/email/i), 'jane@example.com')
    await user.type(screen.getByLabelText(/date of birth/i), '1990-01-01')
    await user.click(screen.getByRole('button', { name: /add customer/i }))

    expect(onSubmit).toHaveBeenCalledWith({
      full_name: 'Jane Doe',
      email: 'jane@example.com',
      date_of_birth: '1990-01-01',
    })
    expect(screen.getByLabelText(/full name/i)).toHaveValue('')
  })
})
