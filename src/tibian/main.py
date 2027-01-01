from datetime import date

from tibian.config import load_config
from tibian.tickets import (
    announce_birthdays,
    collect_open_tickets,
    filter_for_birthday_tickets,
)


def main() -> None:
    reference_date = date.today()
    tibian_config = load_config()

    open_tickets = collect_open_tickets(tibian_config.sources)
    birthday_tickets = filter_for_birthday_tickets(open_tickets, reference_date)

    announce_birthdays(tibian_config.destinations, birthday_tickets, report_date=reference_date)


if __name__ == "__main__":
    main()
