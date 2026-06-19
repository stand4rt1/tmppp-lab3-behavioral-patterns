from core.ticket import Ticket


class TicketHandler:
    def __init__(self):
        self.next_handler = None

    def set_next(self, handler):
        self.next_handler = handler
        return handler

    def handle(self, ticket: Ticket) -> None:
        if self.next_handler:
            self.next_handler.handle(ticket)


class CategoryValidationHandler(TicketHandler):
    def handle(self, ticket: Ticket) -> None:
        if not ticket.category:
            print(f"[Chain] Ticket #{ticket.ticket_id} has no category.")
            return

        print(f"[Chain] Category validated for ticket #{ticket.ticket_id}.")
        super().handle(ticket)


class PriorityValidationHandler(TicketHandler):
    def handle(self, ticket: Ticket) -> None:
        if ticket.priority == "Undefined":
            print(f"[Chain] Ticket #{ticket.ticket_id} has undefined priority.")
            return

        print(f"[Chain] Priority validated for ticket #{ticket.ticket_id}.")
        super().handle(ticket)


class AssignmentHandler(TicketHandler):
    def handle(self, ticket: Ticket) -> None:
        if ticket.priority == "High":
            ticket.assignee = "Senior Support Specialist"
        elif ticket.priority == "Medium":
            ticket.assignee = "Support Specialist"
        else:
            ticket.assignee = "Junior Support Specialist"

        print(f"[Chain] Ticket #{ticket.ticket_id} assigned to {ticket.assignee}.")
        super().handle(ticket)


class FinalProcessingHandler(TicketHandler):
    def handle(self, ticket: Ticket) -> None:
        print(f"[Chain] Ticket #{ticket.ticket_id} successfully processed.")