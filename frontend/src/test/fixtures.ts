import type { Break, CaseView } from '../api/types'

export const sampleBreak: Break = {
  break_id: 'BRK-0001',
  trade_id: 'T-1001',
  counterparty_id: 'CP-001',
  raised_at: '2026-12-22T07:45:00+05:30',
  source: 'break_file',
  description: 'SSI mismatch: counterparty quotes a different account.',
  field: 'account_number',
  our_value: '**********8901',
  their_value: '**********0000',
  email_id: null,
  counterparty_message: null,
  status: 'new',
}

export const newCase: CaseView = {
  break_record: sampleBreak,
  status: 'new',
  triage: null,
  citations: [],
  lookups: {},
  proposal: null,
  decision: null,
  escalation_reason: null,
  risk_flags: [],
  tool_calls: [],
  steps: 0,
}

export const awaitingCase: CaseView = {
  ...newCase,
  break_record: { ...sampleBreak, status: 'awaiting_approval' },
  status: 'awaiting_approval',
  triage: {
    break_type: 'ssi_mismatch',
    severity: 'high',
    missing_fields: [],
    next_step: 'lookup_and_propose',
    confidence: 0.85,
    rationale: 'matched keywords',
  },
  citations: [{ doc_id: 'SOP-001', section: 'Steps', snippet: 'Look up the trade…', score: 0.6 }],
  proposal: {
    channel: 'email',
    summary: 'Please confirm the SSI for trade T-1001.',
    subject: '[T-1001] Settlement break: please confirm details',
    body: 'Dear counterparty, please confirm.',
    batch_instruction: null,
    requires_approval: true,
  },
  tool_calls: ['get_trade', 'get_ssi'],
  steps: 6,
}

export const jsonResponse = (body: unknown, status = 200) =>
  new Response(JSON.stringify(body), { status })
