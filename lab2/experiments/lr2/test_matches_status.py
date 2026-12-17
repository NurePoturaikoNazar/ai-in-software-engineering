"""Ті самі перевірки, що й test_matches_priority у tests/test_filters.py."""

import pytest
from matches_status import matches_status

RECORD = {"id": 1, "status": "NEW", "priority": "high"}


@pytest.mark.parametrize(("value", "expected"), [(None, True), ("NEW", True), ("RESOLVED", False)])
def test_matches_status(value, expected):
    record = dict(RECORD)
    assert matches_status(record, value) is expected
    assert record == RECORD
