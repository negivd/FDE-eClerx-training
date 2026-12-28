from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel

from kyc_backend.models import Customer, CustomerCreate, KycStatus
from kyc_backend.services.customer_service import (
    CustomerNotFoundError,
    CustomerService,
    get_customer_service,
)

router = APIRouter(prefix="/customers", tags=["customers"])

ServiceDep = Annotated[CustomerService, Depends(get_customer_service)]


class StatusUpdate(BaseModel):
    kyc_status: KycStatus


@router.get("", response_model=list[Customer])
def list_customers(service: ServiceDep) -> list[Customer]:
    return service.list()


@router.post("", response_model=Customer, status_code=status.HTTP_201_CREATED)
def create_customer(payload: CustomerCreate, service: ServiceDep) -> Customer:
    return service.create(payload)


@router.get("/{customer_id}", response_model=Customer)
def get_customer(customer_id: UUID, service: ServiceDep) -> Customer:
    try:
        return service.get(customer_id)
    except CustomerNotFoundError as exc:
        raise HTTPException(status_code=404, detail="Customer not found") from exc


@router.patch("/{customer_id}/status", response_model=Customer)
def update_status(customer_id: UUID, payload: StatusUpdate, service: ServiceDep) -> Customer:
    try:
        return service.update_status(customer_id, payload.kyc_status)
    except CustomerNotFoundError as exc:
        raise HTTPException(status_code=404, detail="Customer not found") from exc
