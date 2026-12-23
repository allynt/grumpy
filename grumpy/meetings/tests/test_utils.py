import pytest

from datetime import date, datetime

from grumpy.meetings import utils

@pytest.mark.parametrize(
    ("today", "expected"),
    [
        (date(2024, 1, 31), datetime(2024, 2, 29, 19, 0)),
        (date(2024, 5, 1), datetime(2024, 6, 27, 19, 0)),
        (date(2024, 12, 31), datetime(2025, 1, 30, 19, 0)),
    ],
)
def test_next_last_thursday_at_1900(monkeypatch, today, expected):
    class FixedDate(date):
        @classmethod
        def today(cls):
            return today

    monkeypatch.setattr(utils, "date", FixedDate)

    assert utils.next_last_thursday_at_1900() == expected
