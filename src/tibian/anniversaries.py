from calendar import isleap
from datetime import date


def anniversary_years(start: date, reference_date: date) -> int | None:
    """Return completed years on an anniversary, or None on any other day."""
    if start.year >= reference_date.year:
        return None

    anniversary = (start.month, start.day)
    if anniversary == (2, 29) and not isleap(reference_date.year):
        anniversary = (2, 28)

    if (reference_date.month, reference_date.day) != anniversary:
        return None

    return reference_date.year - start.year
