from datetime import date

import pytest

from tibian.anniversaries import anniversary_years


@pytest.mark.parametrize(
    ("creation_date", "reference_date", "expected_years"),
    [
        (date(2019, 3, 1), date(2022, 3, 1), 3),
        (date(2021, 2, 1), date(2022, 3, 1), None),
        (date(2021, 3, 2), date(2022, 3, 1), None),
        (date(2025, 3, 1), date(2025, 3, 1), None),
        (date(2026, 3, 1), date(2025, 3, 1), None),
        (date(2020, 2, 28), date(2023, 2, 28), 3),
        (date(2020, 2, 28), date(2024, 2, 29), None),
    ],
)
def test_counts_years_only_on_anniversaries(creation_date, reference_date, expected_years):
    assert anniversary_years(creation_date, reference_date) == expected_years


@pytest.mark.parametrize(
    ("reference_date", "expected_years"),
    [
        (date(2023, 2, 28), 3),
        (date(2024, 2, 28), None),
        (date(2024, 2, 29), 4),
        (date(2025, 3, 1), None),
    ],
)
def test_february_29_anniversary_falls_on_last_day_of_february(reference_date, expected_years):
    assert anniversary_years(date(2020, 2, 29), reference_date) == expected_years
