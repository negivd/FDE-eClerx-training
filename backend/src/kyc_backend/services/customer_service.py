"""Customer service backed by an in-memory store.

Swap `InMemoryCustomerRepository` for a database-backed repository later;
routes depend only on `CustomerService`.
"""

from uuid import UUID

from kyc_backend.models import Customer, CustomerCreate, KycStatus


class CustomerNotFoundError(Exception):
    pass


class InMemoryCustomerRepository:
    def __init__(self) -> None:
        self._items: dict[UUID, Customer] = {}

    def add(self, customer: Customer) -> Customer:
        self._items[customer.id] = customer
        return customer

    def get(self, customer_id: UUID) -> Customer | None:
        return self._items.get(customer_id)

    def list(self) -> list[Customer]:
        return list(self._items.values())


class CustomerService:
    def __init__(self, repository: InMemoryCustomerRepository) -> None:
        self._repo = repository

    def create(self, data: CustomerCreate) -> Customer:
        return self._repo.add(Customer(**data.model_dump()))

    def get(self, customer_id: UUID) -> Customer:
        customer = self._repo.get(customer_id)
        if customer is None:
            raise CustomerNotFoundError(customer_id)
        return customer

    def list(self) -> list[Customer]:
        return self._repo.list()

    def update_status(self, customer_id: UUID, status: KycStatus) -> Customer:
        customer = self.get(customer_id)
        updated = customer.model_copy(update={"kyc_status": status})
        return self._repo.add(updated)


_service = CustomerService(InMemoryCustomerRepository())


def get_customer_service() -> CustomerService:
    """FastAPI dependency. Override in tests via `app.dependency_overrides`."""
    return _service
