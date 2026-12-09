def collect_tenant_audit_events(event: str, bucket: list[str] = []) -> list[str]:  # noqa: B006
    """Tái hiện lỗi rò sự kiện giữa hai lần gọi cho hai tenant.

    Hai lần gọi không truyền bucket cần có danh sách độc lập. Khi truyền bucket,
    hàm cần nối sự kiện vào danh sách đó.
    """
    bucket.append(event)
    return bucket
