// Keep in sync with backend/src/kyc_backend/models
export type KycStatus = 'pending' | 'in_review' | 'approved' | 'rejected'

export interface Customer {
  id: string
  full_name: string
  email: string
  date_of_birth: string
  kyc_status: KycStatus
  created_at: string
}

export interface CustomerCreate {
  full_name: string
  email: string
  date_of_birth: string
}
