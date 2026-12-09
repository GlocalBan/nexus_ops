class DomainStateError(Exception):
    """The requested domain state change is invalid."""


class TenantIsolationError(Exception):
    """The requested order is unavailable to the tenant."""
