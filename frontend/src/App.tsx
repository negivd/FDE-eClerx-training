import { useCallback, useEffect, useState } from 'react'
import { api } from './api/client'
import type { Customer, CustomerCreate } from './api/types'
import { CustomerForm } from './components/CustomerForm'
import { CustomerList } from './components/CustomerList'

function App() {
  const [customers, setCustomers] = useState<Customer[]>([])
  const [error, setError] = useState<string | null>(null)

  const refresh = useCallback(
    () =>
      api
        .listCustomers()
        .then((data) => {
          setCustomers(data)
          setError(null)
        })
        .catch((e: Error) => setError(e.message)),
    [],
  )

  useEffect(() => {
    void refresh()
  }, [refresh])

  const handleCreate = async (data: CustomerCreate) => {
    try {
      await api.createCustomer(data)
      await refresh()
    } catch (e) {
      setError((e as Error).message)
    }
  }

  return (
    <main>
      <h1>KYC Portal</h1>
      {error && <p role="alert">{error}</p>}
      <CustomerForm onSubmit={handleCreate} />
      <CustomerList customers={customers} />
    </main>
  )
}

export default App
