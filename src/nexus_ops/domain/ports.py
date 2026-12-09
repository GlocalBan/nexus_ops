from typing import Protocol

from nexus_ops.domain.entities import OrderEntity


class OrderRepositoryProtocol(Protocol):
    def save(self, order: OrderEntity) -> None: ...

    def get_by_tenant(self, tenant_id: str, order_id: str) -> OrderEntity | None: ...
