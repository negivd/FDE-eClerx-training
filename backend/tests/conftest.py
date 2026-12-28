from collections.abc import Iterator

import pytest
from fastapi.testclient import TestClient

from kyc_backend.main import create_app
from kyc_backend.services.customer_service import (
    CustomerService,
    InMemoryCustomerRepository,
    get_customer_service,
)


@pytest.fixture
def service() -> CustomerService:
    return CustomerService(InMemoryCustomerRepository())


@pytest.fixture
def client(service: CustomerService) -> Iterator[TestClient]:
    app = create_app()
    app.dependency_overrides[get_customer_service] = lambda: service
    with TestClient(app) as c:
        yield c
