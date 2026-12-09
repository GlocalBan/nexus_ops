from decimal import Decimal
from enum import StrEnum

from pydantic import BaseModel, Field


class OrderStatus(StrEnum):
    PENDING = "pending"
    PAID = "paid"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class OrderEntity(BaseModel):
    id: str
    tenant_id: str
    amount: Decimal = Field(gt=0)
    status: OrderStatus = OrderStatus.PENDING
    tags: list[str] = Field(default_factory=list)

    def transition_to(self, new_status: OrderStatus) -> None:
        # Gợi ý: xét cả trạng thái hiện tại và trạng thái đích trước khi cập nhật.
        raise NotImplementedError("TODO: Kiểm tra quy tắc chuyển trạng thái đơn hàng.")
