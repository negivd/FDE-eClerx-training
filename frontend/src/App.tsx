import { useCallback, useEffect, useState } from 'react'
import { api } from './api/client'
import type { ApprovalDecision, Break, CaseView } from './api/types'
import { ApprovalPanel } from './components/ApprovalPanel'
import { BreakDetail } from './components/BreakDetail'
import { BreakQueue } from './components/BreakQueue'

function App() {
  const [breaks, setBreaks] = useState<Break[]>([])
  const [selected, setSelected] = useState<CaseView | null>(null)
  const [busy, setBusy] = useState(false)
  const [error, setError] = useState<string | null>(null)

  const run = useCallback(async (fn: () => Promise<void>) => {
    setBusy(true)
    try {
      await fn()
      setError(null)
    } catch (e) {
      setError((e as Error).message)
    } finally {
      setBusy(false)
    }
  }, [])

  useEffect(() => {
    let cancelled = false
    api
      .listBreaks()
      .then((data) => !cancelled && setBreaks(data))
      .catch((e: Error) => !cancelled && setError(e.message))
    return () => {
      cancelled = true
    }
  }, [])

  const select = (breakId: string) => run(async () => setSelected(await api.getCase(breakId)))

  const triage = () =>
    run(async () => {
      if (!selected) return
      setSelected(await api.triageBreak(selected.break_record.break_id))
      setBreaks(await api.listBreaks())
    })

  const decide = (decision: ApprovalDecision) =>
    run(async () => {
      if (!selected) return
      setSelected(await api.submitDecision(selected.break_record.break_id, decision))
      setBreaks(await api.listBreaks())
    })

  return (
    <main>
      <header>
        <h1>Settlement Desk Copilot</h1>
        <p className="muted">Northbridge Securities · settlement operations (synthetic data)</p>
      </header>
      {error && <p role="alert">{error}</p>}
      <div className="layout">
        <BreakQueue
          breaks={breaks}
          selectedId={selected?.break_record.break_id ?? null}
          onSelect={select}
        />
        {selected && (
          <div>
            <BreakDetail caseView={selected} onTriage={triage} busy={busy} />
            {selected.status === 'awaiting_approval' && selected.proposal && (
              <ApprovalPanel
                key={selected.break_record.break_id}
                proposal={selected.proposal}
                onDecide={decide}
                busy={busy}
              />
            )}
          </div>
        )}
      </div>
    </main>
  )
}

export default App
