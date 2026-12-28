import { render, screen } from '@testing-library/react'
import type { Customer } from '../api/types'
import { CustomerList } from './CustomerList'

const customer: Customer = {
  id: '1',
  full_name: 'Jane Doe',
  email: 'jane@example.com',
  date_of_birth: '1990-01-01',
  kyc_status: 'pending',
  created_at: '2026-01-01T00:00:00',
}

describe('CustomerList', () => {
  it('shows an empty state', () => {
    render(<CustomerList customers={[]} />)
    expect(screen.getByText(/no customers yet/i)).toBeInTheDocument()
  })

  it('renders customers', () => {
    render(<CustomerList customers={[customer]} />)
    expect(screen.getByText('Jane Doe')).toBeInTheDocument()
    expect(screen.getByText('pending')).toBeInTheDocument()
  })
})
