import datetime
from unittest import mock

import pytest

from tibian.tickets import (
    BirthdayTicket,
    Ticket,
    announce_birthdays,
    collect_open_tickets,
    filter_for_birthday_tickets,
)


class TestTickets:
    def test_ticket_construction(self):
        Ticket("A", "ABC Ticket subscription", "open", datetime.date(2019, 2, 1))

    def test_ticket_birthday_on_reference_date(self):
        t = Ticket("A", "ABC Ticket subscription", "open", datetime.date(2019, 3, 1))
        assert t.is_tickets_birthday(datetime.date(2022, 3, 1))

    @pytest.mark.parametrize(
        "day_of_ticket",
        [
            datetime.date(2022, 3, 1),
            datetime.date(2021, 2, 1),
            datetime.date(2021, 3, 2),
        ],
    )
    def test_ticket_has_no_birthday_on_reference_date(self, day_of_ticket):
        t = Ticket("A", "ABC Ticket subscription", "open", day_of_ticket)
        assert not t.is_tickets_birthday(datetime.date(2022, 3, 1))

    @pytest.mark.parametrize(
        ("created", "reference_date", "expected_years"),
        [
            ("2020-02-29", "2023-02-28", [3]),
            ("2020-02-29", "2024-02-28", []),
            ("2020-02-29", "2024-02-29", [4]),
            ("2020-02-29", "2025-03-01", []),
            ("2020-02-28", "2024-02-29", []),
            ("2025-03-01", "2025-03-01", []),
            ("2026-03-01", "2025-03-01", []),
        ],
    )
    def test_birthday_filter_calendar_boundaries(self, created, reference_date, expected_years):
        ticket = Ticket("A", "Test ticket", "open", datetime.date.fromisoformat(created))

        day = datetime.date.fromisoformat(reference_date)
        birthdays = filter_for_birthday_tickets([ticket], day)

        assert [birthday.years for birthday in birthdays] == expected_years

    def test_birthday_filter_preserves_original_ticket(self):
        ticket = Ticket("A", "Test ticket", "open", datetime.date(2021, 3, 1))

        [birthday] = filter_for_birthday_tickets([ticket], datetime.date(2022, 3, 1))

        assert birthday.ticket is ticket

    def test_completed_years_on_different_anniversaries(self):
        ticket = Ticket("B", "DEF Ticket birthday", "open", datetime.date(2018, 3, 1))

        [first] = filter_for_birthday_tickets([ticket], datetime.date(2019, 3, 1))
        assert filter_for_birthday_tickets([ticket], datetime.date(2022, 2, 28)) == []
        [fourth] = filter_for_birthday_tickets([ticket], datetime.date(2022, 3, 1))

        assert first.years == 1
        assert fourth.years == 4

    def test_filter_for_birthday_tickets(self):
        reference_date = datetime.date(2022, 3, 1)
        matching = Ticket("A", "Opened a year ago", "open", datetime.date(2021, 3, 1))
        tickets = [
            Ticket("E", "Leap-day ticket", "open", datetime.date(2020, 2, 29)),
            matching,
            Ticket("B", "ABC test ticket opened today", "open", datetime.date(2022, 3, 1)),
            Ticket("C", "ABC test ticket not on this day", "open", datetime.date(2021, 4, 2)),
            Ticket("D", "ABC test ticket not on this month", "open", datetime.date(2021, 5, 1)),
        ]

        result = filter_for_birthday_tickets(tickets, reference_date)

        assert result == [BirthdayTicket(matching, years=1)]

    def test_collect_open_tickets__two_sources__all_collected(self):
        t1 = [
            Ticket("A", "ABC test ticket opened a year ago", "open", datetime.date(2021, 3, 1)),
            Ticket("B", "ABC test ticket opened today", "open", datetime.date(2022, 3, 1)),
        ]
        t2 = [
            Ticket("C", "ABC test ticket not on this day", "open", datetime.date(2021, 4, 2)),
            Ticket("D", "ABC test ticket not on this month", "open", datetime.date(2021, 5, 1)),
        ]
        s1 = mock.Mock(get_open_tickets=mock.Mock(return_value=t1))
        s2 = mock.Mock(get_open_tickets=mock.Mock(return_value=t2))

        open_tickets = collect_open_tickets([s1, s2])

        assert open_tickets == t1 + t2

    def test_collect_open_tickets__no_sources(self):
        open_tickets = collect_open_tickets([])

        assert open_tickets == []

    def test_announce_birthdays__multiple_targets(self):
        ts = [mock.Mock(), mock.Mock()]
        birthday_tickets = [mock.Mock(), mock.Mock()]

        announce_birthdays(ts, birthday_tickets)

        for t in ts:
            t.announce_birthdays.assert_called_once_with(birthday_tickets)
