from datetime import date

import pytest

from tibian.anniversaries import anniversary_years


@pytest.mark.parametrize(
    ("start", "reference_date", "expected_years"),
    [
        ("2019-03-01", "2022-03-01", 3),
        ("2021-02-01", "2022-03-01", None),
        ("2021-03-02", "2022-03-01", None),
        ("2025-03-01", "2025-03-01", None),
        ("2026-03-01", "2025-03-01", None),
        ("2020-02-29", "2023-02-28", 3),
        ("2020-02-29", "2024-02-28", None),
        ("2020-02-29", "2024-02-29", 4),
        ("2020-02-29", "2025-03-01", None),
        ("2020-02-28", "2024-02-29", None),
        ("2020-02-28", "2023-02-28", 3),
    ],
)
def test_anniversary_years(start, reference_date, expected_years):
    years = anniversary_years(date.fromisoformat(start), date.fromisoformat(reference_date))
    assert years == expected_years
