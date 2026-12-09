from nexus_ops.domain.entities import OrderEntity
from nexus_ops.domain.ports import OrderRepositoryProtocol


class InMemoryOrderRepository(OrderRepositoryProtocol):
    def __init__(self) -> None:
        self._orders: dict[str, dict[str, OrderEntity]] = {}

    def save(self, order: OrderEntity) -> None:
        # Gợi ý: mã đơn chỉ cần duy nhất trong phạm vi một tenant.
        raise NotImplementedError("TODO: Lưu đơn hàng trong phạm vi tenant.")

    def get_by_tenant(self, tenant_id: str, order_id: str) -> OrderEntity | None:
        # Gợi ý: tenant chưa có dữ liệu là trường hợp tra cứu bình thường.
        raise NotImplementedError("TODO: Tìm đơn hàng trong phạm vi tenant.")
