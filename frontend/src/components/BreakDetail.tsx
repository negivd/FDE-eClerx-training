import type { CaseView } from '../api/types'
import { label } from './format'

interface Props {
  caseView: CaseView
  onTriage: () => void
  busy?: boolean
}

export function BreakDetail({ caseView, onTriage, busy = false }: Props) {
  const { break_record: b, triage, citations, status } = caseView
  return (
    <section aria-label="Break detail">
      <h2>
        {b.break_id} · {b.trade_id}
      </h2>
      <p>{b.description}</p>
      <dl>
        <dt>Field</dt>
        <dd>{b.field || '—'}</dd>
        <dt>Our value</dt>
        <dd>{b.our_value || '—'}</dd>
        <dt>Their value</dt>
        <dd>{b.their_value || '—'}</dd>
        <dt>Status</dt>
        <dd>{label(status)}</dd>
      </dl>

      {status === 'new' && (
        <button type="button" onClick={onTriage} disabled={busy}>
          {busy ? 'Triaging…' : 'Run copilot triage'}
        </button>
      )}

      {triage && (
        <div aria-label="Triage">
          <h3>Triage</h3>
          <p>
            <strong>{label(triage.break_type)}</strong> · severity {triage.severity} · confidence{' '}
            {Math.round(triage.confidence * 100)}%
          </p>
          {triage.rationale && <p>{triage.rationale}</p>}
        </div>
      )}

      {caseView.escalation_reason && (
        <p role="status" className="warning">
          Escalated to a senior analyst: {caseView.escalation_reason}
        </p>
      )}

      {citations.length > 0 && (
        <div aria-label="Cited SOPs">
          <h3>Cited SOPs</h3>
          <ul>
            {citations.map((c) => (
              <li key={`${c.doc_id}-${c.section}`}>
                <strong>
                  {c.doc_id} / {c.section}
                </strong>
                : {c.snippet}
              </li>
            ))}
          </ul>
        </div>
      )}

      {caseView.tool_calls.length > 0 && (
        <p className="muted">Tools used: {caseView.tool_calls.join(', ')}</p>
      )}
    </section>
  )
}
