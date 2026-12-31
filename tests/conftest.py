import datetime

import pytest


@pytest.fixture
def fixed_today(mocker):
    today = datetime.date(2022, 3, 1)
    mocker.patch("tibian.vars.get_today", return_value=today)
    return today
