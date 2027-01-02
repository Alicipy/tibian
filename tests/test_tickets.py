import datetime
from unittest import mock

from tibian.sources.ticketsource import TicketSource
from tibian.tickets import (
    BirthdayTicket,
    Ticket,
    announce_birthdays,
    collect_open_tickets,
    filter_for_birthday_tickets,
)


class TestTickets:
    def test_ticket_construction(self):
        Ticket(
            "A",
            "ABC Ticket subscription",
            "open",
            datetime.date(2019, 2, 1),
            source_name="engineering",
        )

    def test_birthday_filter_preserves_original_ticket(self):
        ticket = Ticket(
            "A", "Test ticket", "open", datetime.date(2021, 3, 1), source_name="engineering"
        )

        [birthday] = filter_for_birthday_tickets([ticket], datetime.date(2022, 3, 1))

        assert birthday.ticket is ticket

    def test_completed_years_on_different_anniversaries(self):
        ticket = Ticket(
            "B", "DEF Ticket birthday", "open", datetime.date(2018, 3, 1), source_name="engineering"
        )

        [first] = filter_for_birthday_tickets([ticket], datetime.date(2019, 3, 1))
        assert filter_for_birthday_tickets([ticket], datetime.date(2022, 2, 28)) == []
        [fourth] = filter_for_birthday_tickets([ticket], datetime.date(2022, 3, 1))

        assert first.years == 1
        assert fourth.years == 4

    def test_filter_for_birthday_tickets(self):
        reference_date = datetime.date(2022, 3, 1)
        matching = Ticket(
            "A", "Opened a year ago", "open", datetime.date(2021, 3, 1), source_name="engineering"
        )
        tickets = [
            Ticket(
                "E",
                "Leap-day ticket",
                "open",
                datetime.date(2020, 2, 29),
                source_name="engineering",
            ),
            matching,
            Ticket(
                "B",
                "ABC test ticket opened today",
                "open",
                datetime.date(2022, 3, 1),
                source_name="engineering",
            ),
            Ticket(
                "C",
                "ABC test ticket not on this day",
                "open",
                datetime.date(2021, 4, 2),
                source_name="engineering",
            ),
            Ticket(
                "D",
                "ABC test ticket not on this month",
                "open",
                datetime.date(2021, 5, 1),
                source_name="engineering",
            ),
        ]

        result = filter_for_birthday_tickets(tickets, reference_date)

        assert result == [BirthdayTicket(matching, years=1)]

    def test_same_reference_from_two_sources_stays_distinct_through_filtering(self):
        class ProjectSource(TicketSource):
            def get_open_tickets(self):
                created = datetime.date(2021, 3, 1)
                return [
                    Ticket(ref, "Same title", "open", created, source_name=self.name)
                    for ref in ("42", "43")
                ]

        sources = [ProjectSource(name="engineering"), ProjectSource(name="support")]
        tickets = collect_open_tickets(sources)
        birthdays = filter_for_birthday_tickets(tickets, datetime.date(2022, 3, 1))

        assert tickets[0] != tickets[2]
        assert [(b.ticket.source_name, b.ticket.name) for b in birthdays] == [
            ("engineering", "42"),
            ("engineering", "43"),
            ("support", "42"),
            ("support", "43"),
        ]

    def test_collect_open_tickets__no_sources(self):
        open_tickets = collect_open_tickets([])

        assert open_tickets == []

    def test_announce_birthdays__multiple_targets(self, fixed_today):
        ts = [mock.Mock(), mock.Mock()]
        birthday_tickets = [mock.Mock(), mock.Mock()]

        announce_birthdays(ts, birthday_tickets, report_date=fixed_today)

        for t in ts:
            t.announce_birthdays.assert_called_once_with(birthday_tickets, report_date=fixed_today)
