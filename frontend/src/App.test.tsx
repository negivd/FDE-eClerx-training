import { render, screen } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import App from './App'
import { awaitingCase, jsonResponse, newCase, sampleBreak } from './test/fixtures'

/** Route mocked fetch calls by method + path. */
function mockApi(routes: Record<string, unknown>) {
  return vi.spyOn(globalThis, 'fetch').mockImplementation(async (input, init) => {
    const key = `${init?.method ?? 'GET'} ${String(input)}`
    if (!(key in routes)) return new Response('', { status: 404 })
    return jsonResponse(routes[key])
  })
}

describe('App', () => {
  it('loads the break queue from the API', async () => {
    mockApi({ 'GET /api/breaks': [sampleBreak] })
    render(<App />)
    expect(await screen.findByRole('button', { name: 'BRK-0001' })).toBeInTheDocument()
  })

  it('shows an error when the API fails', async () => {
    vi.spyOn(globalThis, 'fetch').mockResolvedValue(new Response('', { status: 500 }))
    render(<App />)
    expect(await screen.findByRole('alert')).toHaveTextContent(/500/)
  })

  it('selects, triages and approves a break', async () => {
    const fetchMock = mockApi({
      'GET /api/breaks': [sampleBreak],
      'GET /api/breaks/BRK-0001/case': newCase,
      'POST /api/breaks/BRK-0001/triage': awaitingCase,
      'POST /api/breaks/BRK-0001/decision': { ...awaitingCase, status: 'actioned' },
    })
    const user = userEvent.setup()
    render(<App />)

    await user.click(await screen.findByRole('button', { name: 'BRK-0001' }))
    await user.click(await screen.findByRole('button', { name: /run copilot triage/i }))
    await user.click(await screen.findByRole('button', { name: 'Approve' }))

    expect(await screen.findByText('actioned')).toBeInTheDocument()
    const decisionCall = fetchMock.mock.calls.find(([url]) => String(url).endsWith('/decision'))
    expect(JSON.parse(String(decisionCall?.[1]?.body))).toEqual({ action: 'approve' })
  })
})
