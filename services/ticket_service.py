from core.ticket import Ticket


class TicketService:
    def __init__(self):
        self._tickets = []
        self._next_id = 1

    def create_ticket(self, title: str, description: str, category: str, owner: str) -> Ticket:
        ticket = Ticket(
            ticket_id=self._next_id,
            title=title,
            description=description,
            category=category,
            owner=owner
        )

        self._tickets.append(ticket)
        self._next_id += 1

        print(f"[Ticket Service] Ticket #{ticket.ticket_id} created.")
        return ticket

    def get_all_tickets(self) -> list[Ticket]:
        return self._tickets