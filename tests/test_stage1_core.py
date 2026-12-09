import json
from decimal import Decimal

import pytest
from pydantic import SecretStr, ValidationError

from nexus_ops.core.config import AppSettings
from nexus_ops.core.exceptions import DomainStateError, TenantIsolationError
from nexus_ops.core.logging import get_json_logger
from nexus_ops.domain.entities import OrderEntity, OrderStatus
from nexus_ops.domain.ports import OrderRepositoryProtocol
from nexus_ops.labs.break_fix_01 import collect_tenant_audit_events
from nexus_ops.repositories.in_memory import InMemoryOrderRepository
from nexus_ops.services.order_service import OrderService


@pytest.mark.usefixtures("settings_env")
def test_settings_rejects_missing_or_invalid_env(monkeypatch: pytest.MonkeyPatch) -> None:
    for name in ("DATABASE_URL", "LLM_API_KEY", "MAX_RETRIES"):
        with monkeypatch.context() as env:
            env.delenv(name)
            with pytest.raises(ValidationError):
                AppSettings()

    for retries in ("-1", "3.0", "many"):
        monkeypatch.setenv("MAX_RETRIES", retries)
        with pytest.raises(ValidationError):
            AppSettings()

    monkeypatch.setenv("MAX_RETRIES", "0")
    settings = AppSettings()
    assert settings.max_retries == 0
    assert isinstance(settings.llm_api_key, SecretStr)


def test_secret_str_masked_in_structured_log(capsys: pytest.CaptureFixture[str]) -> None:
    dummy_key = "dummy-secret-for-log-test"
    secret = SecretStr(dummy_key)
    get_json_logger().info("settings_loaded", key=secret, provider={"keys": [secret]})

    output = capsys.readouterr().out
    assert dummy_key not in output
    payload = json.loads(output)
    assert payload["event"] == "settings_loaded"
    assert payload["key"] == "**********"
    assert payload["provider"]["keys"] == ["**********"]


def test_tenant_isolation_no_shared_mutable_state() -> None:
    repo = InMemoryOrderRepository()
    order_a = OrderEntity(id="shared-id", tenant_id="tenant-a", amount=Decimal("10.25"))
    order_b = OrderEntity(id="shared-id", tenant_id="tenant-b", amount=Decimal("20.50"))
    repo.save(order_a)
    repo.save(order_b)

    stored_a = repo.get_by_tenant("tenant-a", "shared-id")
    stored_b = repo.get_by_tenant("tenant-b", "shared-id")
    assert stored_a == order_a
    assert stored_b == order_b
    assert stored_a is not None
    assert stored_b is not None
    stored_a.tags.append("priority")
    assert stored_b.tags == []
    assert repo.get_by_tenant("tenant-c", "shared-id") is None
    assert repo.get_by_tenant("tenant-a", "missing-id") is None
    assert InMemoryOrderRepository().get_by_tenant("tenant-a", "shared-id") is None


@pytest.mark.parametrize(
    ("current", "target", "allowed"),
    [
        (OrderStatus.PENDING, OrderStatus.PAID, True),
        (OrderStatus.PENDING, OrderStatus.CANCELLED, True),
        (OrderStatus.PAID, OrderStatus.COMPLETED, True),
        (OrderStatus.PENDING, OrderStatus.COMPLETED, False),
        (OrderStatus.PAID, OrderStatus.PENDING, False),
        (OrderStatus.PAID, OrderStatus.CANCELLED, False),
        (OrderStatus.COMPLETED, OrderStatus.CANCELLED, False),
        (OrderStatus.CANCELLED, OrderStatus.PAID, False),
    ],
)
def test_order_state_transition_parametrized(
    current: OrderStatus, target: OrderStatus, allowed: bool
) -> None:
    order = OrderEntity(id="order-1", tenant_id="tenant-a", amount=Decimal("4.99"), status=current)
    if allowed:
        order.transition_to(target)
        assert order.status == target
    else:
        with pytest.raises(DomainStateError):
            order.transition_to(target)
        assert order.status == current


def test_order_service_decoupled_via_protocol() -> None:
    class RecordingRepository:
        def __init__(self) -> None:
            self.saved: OrderEntity | None = None
            self.lookups: list[tuple[str, str]] = []

        def save(self, order: OrderEntity) -> None:
            self.saved = order

        def get_by_tenant(self, tenant_id: str, order_id: str) -> OrderEntity | None:
            self.lookups.append((tenant_id, order_id))
            return self.saved

    fake = RecordingRepository()
    repo: OrderRepositoryProtocol = fake
    service = OrderService(repo)
    order = service.create_order("tenant-a", "order-1", Decimal("12.34"))

    assert fake.saved is order
    assert service.get_order("tenant-a", "order-1") is order
    with pytest.raises(TenantIsolationError):
        service.get_order("tenant-b", "order-1")
    assert fake.lookups == [("tenant-a", "order-1"), ("tenant-b", "order-1")]


def test_break_fix_01_no_mutable_default_leak() -> None:
    first = collect_tenant_audit_events("tenant-a:created")
    second = collect_tenant_audit_events("tenant-b:created")
    explicit_bucket = ["tenant-c:opened"]
    assert collect_tenant_audit_events("tenant-c:created", explicit_bucket) is explicit_bucket
    assert second == ["tenant-b:created"]
    assert first == ["tenant-a:created"]
