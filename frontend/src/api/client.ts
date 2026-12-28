import type { Customer, CustomerCreate } from './types'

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
  health: () => request<{ status: string; version: string }>('/health'),
  listCustomers: () => request<Customer[]>('/customers'),
  createCustomer: (data: CustomerCreate) =>
    request<Customer>('/customers', { method: 'POST', body: JSON.stringify(data) }),
}
