import type { ApprovalDecision, Break, CaseView } from './types'

const BASE_URL = import.meta.env.VITE_API_BASE_URL ?? '/api'

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const res = await fetch(`${BASE_URL}${path}`, {
    headers: { 'Content-Type': 'application/json' },
    ...init,
  })
  if (!res.ok) {
    throw new Error(`Request failed: ${res.status} ${res.statusText}`)
  }
  return (await res.json()) as T
}

export const api = {
  health: () => request<{ status: string; version: string; use_mocks: boolean }>('/health'),
  listBreaks: () => request<Break[]>('/breaks'),
  getCase: (breakId: string) => request<CaseView>(`/breaks/${breakId}/case`),
  triageBreak: (breakId: string) =>
    request<CaseView>(`/breaks/${breakId}/triage`, { method: 'POST' }),
  submitDecision: (breakId: string, decision: ApprovalDecision) =>
    request<CaseView>(`/breaks/${breakId}/decision`, {
      method: 'POST',
      body: JSON.stringify(decision),
    }),
}
