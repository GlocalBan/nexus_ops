import structlog
from pydantic import SecretStr


def _serialize_value(value: object) -> str:
    if isinstance(value, SecretStr):
        return str(value)
    return repr(value)


def get_json_logger() -> structlog.BoundLogger:
    return structlog.BoundLogger(
        structlog.PrintLogger(),
        [
            structlog.processors.add_log_level,
            structlog.processors.JSONRenderer(default=_serialize_value),
        ],
        {},
    )
