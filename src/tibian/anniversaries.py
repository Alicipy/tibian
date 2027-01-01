from calendar import isleap
from datetime import date


def anniversary_years(creation_date: date, reference_date: date) -> int | None:
    """Return years since creation if the reference date is a ticket anniversary."""
    if creation_date.year >= reference_date.year:
        return None

    anniversary = (creation_date.month, creation_date.day)
    if anniversary == (2, 29) and not isleap(reference_date.year):
        anniversary = (2, 28)

    if (reference_date.month, reference_date.day) != anniversary:
        return None

    return reference_date.year - creation_date.year
