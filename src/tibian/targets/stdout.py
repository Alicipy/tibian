from collections.abc import Sequence
from datetime import date
from typing import TYPE_CHECKING, Literal

from tibian.targets.target import Target

if TYPE_CHECKING:
    from tibian.tickets import BirthdayTicket


class StdoutTarget(Target):
    type: Literal["stdout"] = "stdout"

    def announce_birthdays(
        self, birthday_tickets: Sequence["BirthdayTicket"], *, report_date: date
    ) -> None:
        for birthday in birthday_tickets:
            ticket = birthday.ticket
            print(f"{ticket.name} '{ticket.title}': {birthday.years}")
