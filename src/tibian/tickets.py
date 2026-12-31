import datetime
from calendar import monthrange
from collections.abc import Sequence
from dataclasses import astuple, dataclass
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
        if created.year >= today.year or created.month != today.month:
            return False

        # February 29 birthdays fall on February 28 in non-leap years.
        last_day = monthrange(today.year, today.month)[1]
        return today.day == min(created.day, last_day)


@dataclass
class BirthdayTicket(Ticket):
    @property
    def age(self) -> int:
        return tb_vars.get_today().year - self.creation_date.year


def filter_for_birthday_tickets(open_tickets: list[Ticket]) -> list[BirthdayTicket]:
    return [BirthdayTicket(*astuple(t)) for t in open_tickets if t.is_tickets_birthday()]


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
