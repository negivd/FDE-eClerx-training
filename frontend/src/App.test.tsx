import { render, screen } from '@testing-library/react'
import App from './App'

describe('App', () => {
  it('loads and displays customers from the API', async () => {
    vi.spyOn(globalThis, 'fetch').mockResolvedValue(
      new Response(
        JSON.stringify([
          {
            id: '1',
            full_name: 'Jane Doe',
            email: 'jane@example.com',
            date_of_birth: '1990-01-01',
            kyc_status: 'approved',
            created_at: '2026-01-01T00:00:00',
          },
        ]),
        { status: 200 },
      ),
    )
    render(<App />)
    expect(await screen.findByText('Jane Doe')).toBeInTheDocument()
  })

  it('shows an error when the API fails', async () => {
    vi.spyOn(globalThis, 'fetch').mockResolvedValue(new Response('', { status: 500 }))
    render(<App />)
    expect(await screen.findByRole('alert')).toHaveTextContent(/500/)
  })
})
