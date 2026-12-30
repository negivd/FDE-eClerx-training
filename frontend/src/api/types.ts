// Mirrors backend/src/sdc/domain/models.py. Keep in sync by hand (or generate from /openapi.json).

export type BreakType =
  | 'ssi_mismatch'
  | 'missing_or_wrong_allocation'
  | 'price_or_quantity_mismatch'
  | 'unmatched_confirmation'
  | 'corporate_action_impact'
  | 'insufficient_securities'
  | 'unknown'

export type Severity = 'low' | 'medium' | 'high'

export type BreakStatus =
  | 'new'
  | 'awaiting_approval'
  | 'actioned'
  | 'rejected'
  | 'escalated'
  | 'budget_exceeded'

export interface Break {
  break_id: string
  trade_id: string
  counterparty_id: string
  raised_at: string
  source: 'break_file' | 'email'
  description: string
  field: string
  our_value: string
  their_value: string
  email_id: string | null
  counterparty_message: string | null
  status: BreakStatus
}

export interface TriageResult {
  break_type: BreakType
  severity: Severity
  missing_fields: string[]
  next_step: string
  confidence: number
  rationale: string
}

export interface Citation {
  doc_id: string
  section: string
  snippet: string
  score: number
}

export interface BatchInstruction {
  break_id: string
  trade_id: string
  action: string
  field: string
  value: string
}

export interface Proposal {
  channel: 'email' | 'batch'
  summary: string
  subject: string
  body: string
  batch_instruction: BatchInstruction | null
  requires_approval: boolean
}

export type DecisionAction = 'approve' | 'edit' | 'reject'

export interface ApprovalDecision {
  action: DecisionAction
  reviewer?: string
  edited_body?: string | null
  comment?: string | null
}

export interface CaseView {
  break_record: Break
  status: BreakStatus
  triage: TriageResult | null
  citations: Citation[]
  lookups: Record<string, unknown>
  proposal: Proposal | null
  decision: ApprovalDecision | null
  escalation_reason: string | null
  risk_flags: string[]
  tool_calls: string[]
  steps: number
}
