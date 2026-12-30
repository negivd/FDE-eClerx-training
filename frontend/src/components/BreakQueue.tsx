import type { Break } from '../api/types'
import { label } from './format'

interface Props {
  breaks: Break[]
  selectedId: string | null
  onSelect: (breakId: string) => void
}

export function BreakQueue({ breaks, selectedId, onSelect }: Props) {
  if (breaks.length === 0) {
    return <p>No open breaks.</p>
  }
  return (
    <table aria-label="Break queue">
      <thead>
        <tr>
          <th>Break</th>
          <th>Trade</th>
          <th>Counterparty</th>
          <th>Description</th>
          <th>Status</th>
        </tr>
      </thead>
      <tbody>
        {breaks.map((b) => (
          <tr key={b.break_id} aria-selected={b.break_id === selectedId}>
            <td>
              <button type="button" className="link" onClick={() => onSelect(b.break_id)}>
                {b.break_id}
              </button>
            </td>
            <td>{b.trade_id}</td>
            <td>{b.counterparty_id}</td>
            <td>{b.description}</td>
            <td>
              <span className={`status status-${b.status}`}>{label(b.status)}</span>
            </td>
          </tr>
        ))}
      </tbody>
    </table>
  )
}
