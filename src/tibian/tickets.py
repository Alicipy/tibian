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


@dataclass(frozen=True)
class BirthdayTicket:
    ticket: Ticket
    years: int


def filter_for_birthday_tickets(
    open_tickets: list[Ticket], reference_date: datetime.date
) -> list[BirthdayTicket]:
    birthdays = []
    for ticket in open_tickets:
        years = anniversary_years(ticket.creation_date, reference_date)
        if years is not None:
            birthdays.append(BirthdayTicket(ticket, years=years))
    return birthdays


def collect_open_tickets(sources: Sequence["TicketSource"]) -> list[Ticket]:
    open_tickets = []
    for s in sources:
        tickets = s.get_open_tickets()
        open_tickets.extend(tickets)
    return open_tickets


def announce_birthdays(
    targets: Sequence[Target], birthday_tickets: Sequence[BirthdayTicket]
) -> None:
    for target in targets:
        target.announce_birthdays(birthday_tickets)
