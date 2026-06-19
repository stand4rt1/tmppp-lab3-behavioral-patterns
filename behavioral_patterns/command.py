from core.ticket import Ticket
from behavioral_patterns.observer import TicketNotifier


class Command:
    def execute(self) -> None:
        raise NotImplementedError("Subclasses must implement this method.")


class AssignTicketCommand(Command):
    def __init__(self, ticket: Ticket, assignee: str, notifier: TicketNotifier):
        self.ticket = ticket
        self.assignee = assignee
        self.notifier = notifier

    def execute(self) -> None:
        self.ticket.assignee = self.assignee
        print(f"[Command] Ticket #{self.ticket.ticket_id} assigned to {self.assignee}.")
        self.notifier.notify(self.ticket, f"Ticket assigned to {self.assignee}.")


class CloseTicketCommand(Command):
    def __init__(self, ticket: Ticket, notifier: TicketNotifier):
        self.ticket = ticket
        self.notifier = notifier

    def execute(self) -> None:
        self.ticket.status = "Closed"
        print(f"[Command] Ticket #{self.ticket.ticket_id} closed.")
        self.notifier.notify(self.ticket, "Ticket has been closed.")


class CommandInvoker:
    def __init__(self):
        self.history: list[Command] = []

    def execute_command(self, command: Command) -> None:
        command.execute()
        self.history.append(command)