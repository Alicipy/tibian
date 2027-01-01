import json
from collections.abc import Sequence
from datetime import date
from typing import TYPE_CHECKING, Literal

import requests
from pydantic import HttpUrl

if TYPE_CHECKING:
    from tibian.tickets import BirthdayTicket

from tibian.targets.target import Target


class TeamsTarget(Target):
    type: Literal["teams"] = "teams"
    url: HttpUrl

    def announce_birthdays(
        self, birthday_tickets: Sequence["BirthdayTicket"], *, report_date: date
    ) -> None:
        base_content = {
            "@type": "MessageCard",
            "@context": "http://schema.org/extensions",
            "themeColor": "0076D7",
            "summary": "Birthdays",
            "sections": [
                {
                    "activityTitle": report_date.isoformat(),
                    "facts": [],
                    "text": "",
                    "markdown": True,
                }
            ],
        }

        body = base_content["sections"][0]
        assert isinstance(body, dict)

        if birthday_tickets:
            body["facts"] = [
                {
                    "name": birthday.ticket.name,
                    "value": f"{birthday.ticket.title} ({birthday.years} year(s))",
                }
                for birthday in birthday_tickets
            ]
        else:
            body["text"] = "**It's no tickets birthday today :(**"

        headers = {"Content-Type": "application/json"}

        res = requests.post(
            str(self.url), data=json.dumps(base_content), headers=headers, timeout=10
        )

        res.raise_for_status()
