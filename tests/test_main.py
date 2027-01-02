from datetime import date

from freezegun import freeze_time

from tibian.config import TibianConfig
from tibian.main import main
from tibian.targets.teams import TeamsTarget
from tibian.tickets import Ticket


def test_each_run_uses_its_start_date_even_across_midnight(mocker, requests_mock):
    teams = TeamsTarget(name="team", url="https://example.com/webhook")
    requests_mock.post(str(teams.url))
    config = TibianConfig(sources=[], destinations=[teams])
    mocker.patch("tibian.main.load_config", return_value=config)
    ticket = Ticket("A", "Test ticket", "open", date(2021, 12, 31), source_name="engineering")

    with freeze_time("2024-12-31 23:59:59") as clock:

        def collect_tickets(sources):
            clock.tick()
            return [ticket]

        mocker.patch("tibian.main.collect_open_tickets", side_effect=collect_tickets)
        main()
        main()

    first, second = [request.json()["sections"][0] for request in requests_mock.request_history]
    assert first["activityTitle"] == "2024-12-31"
    assert first["facts"] == [{"name": "A", "value": "Test ticket (3 year(s))"}]
    assert second["activityTitle"] == "2025-01-01"
    assert second["facts"] == []
