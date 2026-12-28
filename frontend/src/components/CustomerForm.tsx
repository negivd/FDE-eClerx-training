import { useState, type ChangeEvent, type FormEvent } from 'react'
import type { CustomerCreate } from '../api/types'

interface Props {
  onSubmit: (data: CustomerCreate) => void | Promise<void>
}

const EMPTY: CustomerCreate = { full_name: '', email: '', date_of_birth: '' }

export function CustomerForm({ onSubmit }: Props) {
  const [form, setForm] = useState<CustomerCreate>(EMPTY)

  const update = (field: keyof CustomerCreate) => (e: ChangeEvent<HTMLInputElement>) =>
    setForm((prev) => ({ ...prev, [field]: e.target.value }))

  const handleSubmit = async (e: FormEvent) => {
    e.preventDefault()
    await onSubmit(form)
    setForm(EMPTY)
  }

  return (
    <form onSubmit={handleSubmit} aria-label="New customer">
      <label>
        Full name
        <input value={form.full_name} onChange={update('full_name')} required />
      </label>
      <label>
        Email
        <input type="email" value={form.email} onChange={update('email')} required />
      </label>
      <label>
        Date of birth
        <input type="date" value={form.date_of_birth} onChange={update('date_of_birth')} required />
      </label>
      <button type="submit">Add customer</button>
    </form>
  )
}
