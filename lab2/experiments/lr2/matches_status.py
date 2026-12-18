"""Гілка «без AI»: функцію пише учасник самостійно, без асистента й автодоповнення."""


def matches_status(record: dict, value: str | None) -> bool:
    """None означає «не фільтрувати»; інакше — точна рівність статусу."""
    return value is None or record["status"] == value
