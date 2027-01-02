import datetime
from collections.abc import Sequence
from dataclasses import dataclass
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from tibian.sources.ticketsource import TicketSource

from tibian.anniversaries import anniversary_years
from tibian.targets.target import Target


@dataclass
class Ticket:
    name: str
    title: str
    status: str
    creation_date: datetime.date
    source_name: str


@dataclass(frozen=True)
class BirthdayTicket:
    ticket: Ticket
    years: int


def filter_for_birthday_tickets(
    open_tickets: list[Ticket], reference_date: datetime.date
) -> list[BirthdayTicket]:
    return [
        BirthdayTicket(ticket, years=years)
        for ticket in open_tickets
        if (years := anniversary_years(ticket.creation_date, reference_date))
    ]


def collect_open_tickets(sources: Sequence["TicketSource"]) -> list[Ticket]:
    open_tickets = []
    for s in sources:
        tickets = s.get_open_tickets()
        open_tickets.extend(tickets)
    return open_tickets


def announce_birthdays(
    targets: Sequence[Target],
    birthday_tickets: Sequence[BirthdayTicket],
    *,
    report_date: datetime.date,
) -> None:
    for target in targets:
        target.announce_birthdays(birthday_tickets, report_date=report_date)
