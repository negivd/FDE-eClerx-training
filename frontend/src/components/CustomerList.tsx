import type { Customer } from '../api/types'

interface Props {
  customers: Customer[]
}

export function CustomerList({ customers }: Props) {
  if (customers.length === 0) {
    return <p>No customers yet.</p>
  }
  return (
    <table>
      <thead>
        <tr>
          <th>Name</th>
          <th>Email</th>
          <th>KYC status</th>
        </tr>
      </thead>
      <tbody>
        {customers.map((c) => (
          <tr key={c.id}>
            <td>{c.full_name}</td>
            <td>{c.email}</td>
            <td>{c.kyc_status}</td>
          </tr>
        ))}
      </tbody>
    </table>
  )
}
