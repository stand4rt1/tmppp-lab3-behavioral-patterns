from core.ticket import Ticket


class Observer:
    def update(self, ticket: Ticket, message: str) -> None:
        raise NotImplementedError("Subclasses must implement this method.")


class EmailObserver(Observer):
    def update(self, ticket: Ticket, message: str) -> None:
        print(f"[Observer: Email] Ticket #{ticket.ticket_id}: {message}")


class ManagerObserver(Observer):
    def update(self, ticket: Ticket, message: str) -> None:
        print(f"[Observer: Manager] Ticket #{ticket.ticket_id}: {message}")


class TicketNotifier:
    def __init__(self):
        self._observers: list[Observer] = []

    def attach(self, observer: Observer) -> None:
        self._observers.append(observer)

    def detach(self, observer: Observer) -> None:
        self._observers.remove(observer)

    def notify(self, ticket: Ticket, message: str) -> None:
        for observer in self._observers:
            observer.update(ticket, message)