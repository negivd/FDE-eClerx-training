import { useState } from 'react'
import type { ApprovalDecision, Proposal } from '../api/types'

interface Props {
  proposal: Proposal
  onDecide: (decision: ApprovalDecision) => void | Promise<void>
  busy?: boolean
}

export function ApprovalPanel({ proposal, onDecide, busy = false }: Props) {
  const [body, setBody] = useState(proposal.body)
  const edited = body !== proposal.body

  const approve = () =>
    onDecide(edited ? { action: 'edit', edited_body: body } : { action: 'approve' })

  return (
    <section aria-label="Approval">
      <h3>Proposed action ({proposal.channel === 'batch' ? 'Settlement Core batch' : 'email'})</h3>
      <p className="notice">
        Four-eyes: nothing is sent or written until you approve. You are the second pair of eyes.
      </p>
      <p>
        <strong>{proposal.subject}</strong>
      </p>
      {proposal.batch_instruction && (
        <pre aria-label="Batch instruction">
          {proposal.batch_instruction.action} {proposal.batch_instruction.trade_id}{' '}
          {proposal.batch_instruction.field}={proposal.batch_instruction.value}
        </pre>
      )}
      <label>
        Message
        <textarea rows={8} value={body} onChange={(e) => setBody(e.target.value)} />
      </label>
      <div className="actions">
        <button type="button" onClick={approve} disabled={busy}>
          {edited ? 'Approve with edits' : 'Approve'}
        </button>
        <button
          type="button"
          className="secondary"
          onClick={() => onDecide({ action: 'reject' })}
          disabled={busy}
        >
          Reject
        </button>
      </div>
    </section>
  )
}
