from decimal import Decimal

from nexus_ops.core.exceptions import TenantIsolationError
from nexus_ops.domain.entities import OrderEntity, OrderStatus
from nexus_ops.domain.ports import OrderRepositoryProtocol


class OrderService:
    def __init__(self, repo: OrderRepositoryProtocol) -> None:
        self._repo = repo

    def create_order(self, tenant_id: str, order_id: str, amount: Decimal) -> OrderEntity:
        order = OrderEntity(id=order_id, tenant_id=tenant_id, amount=amount)
        self._repo.save(order)
        return order

    def get_order(self, tenant_id: str, order_id: str) -> OrderEntity:
        order = self._repo.get_by_tenant(tenant_id, order_id)
        if order is None or order.tenant_id != tenant_id:
            raise TenantIsolationError("Order unavailable for this tenant.")
        return order

    def transition_order(
        self, tenant_id: str, order_id: str, new_status: OrderStatus
    ) -> OrderEntity:
        order = self.get_order(tenant_id, order_id)
        order.transition_to(new_status)
        self._repo.save(order)
        return order
