"""Customer / KYC domain models. Extend these as the project evolves."""

from datetime import date, datetime
from enum import StrEnum
from uuid import UUID, uuid4

from pydantic import BaseModel, EmailStr, Field


class KycStatus(StrEnum):
    PENDING = "pending"
    IN_REVIEW = "in_review"
    APPROVED = "approved"
    REJECTED = "rejected"


class CustomerCreate(BaseModel):
    full_name: str = Field(min_length=1, max_length=200)
    email: EmailStr
    date_of_birth: date


class Customer(CustomerCreate):
    id: UUID = Field(default_factory=uuid4)
    kyc_status: KycStatus = KycStatus.PENDING
    created_at: datetime = Field(default_factory=datetime.now)
