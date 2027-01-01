from calendar import isleap
from datetime import date


def anniversary_years(original_date: date, reference_date: date) -> int | None:
    """Return completed years on an anniversary, or None on any other day."""
    if original_date.year >= reference_date.year:
        return None

    anniversary = (original_date.month, original_date.day)
    if anniversary == (2, 29) and not isleap(reference_date.year):
        anniversary = (2, 28)

    if (reference_date.month, reference_date.day) != anniversary:
        return None

    return reference_date.year - original_date.year
