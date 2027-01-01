import datetime

import pytest


@pytest.fixture
def fixed_today():
    return datetime.date(2022, 3, 1)
