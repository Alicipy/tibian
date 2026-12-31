import datetime
from calendar import isleap
from collections.abc import Sequence
from dataclasses import dataclass
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from tibian.sources.ticketsource import TicketSource

import tibian.vars as tb_vars
from tibian.targets.target import Target


@dataclass
class Ticket:
    name: str
    title: str
    status: str
    creation_date: datetime.date

    def is_tickets_birthday(self) -> bool:
        today = tb_vars.get_today()
        created = self.creation_date
        if created.year >= today.year:
            return False

        birthday = (created.month, created.day)
        if birthday == (2, 29) and not isleap(today.year):
            birthday = (2, 28)

        return (today.month, today.day) == birthday


@dataclass
class BirthdayTicket:
    ticket: Ticket

    @property
    def age(self) -> int:
        return tb_vars.get_today().year - self.ticket.creation_date.year


def filter_for_birthday_tickets(open_tickets: list[Ticket]) -> list[BirthdayTicket]:
    return [BirthdayTicket(ticket) for ticket in open_tickets if ticket.is_tickets_birthday()]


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
