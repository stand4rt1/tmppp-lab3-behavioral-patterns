from core.ticket import Ticket


class PriorityStrategy:
    def calculate_priority(self, ticket: Ticket) -> str:
        raise NotImplementedError("Subclasses must implement this method.")


class CategoryPriorityStrategy(PriorityStrategy):
    def calculate_priority(self, ticket: Ticket) -> str:
        category = ticket.category.lower()

        if "security" in category or "access" in category:
            return "High"

        if "hardware" in category:
            return "Medium"

        return "Low"


class KeywordPriorityStrategy(PriorityStrategy):
    def calculate_priority(self, ticket: Ticket) -> str:
        text = f"{ticket.title} {ticket.description}".lower()

        if "urgent" in text or "cannot login" in text or "blocked" in text:
            return "High"

        if "printer" in text or "slow" in text:
            return "Medium"

        return "Low"


class PriorityContext:
    def __init__(self, strategy: PriorityStrategy):
        self.strategy = strategy

    def set_strategy(self, strategy: PriorityStrategy) -> None:
        self.strategy = strategy

    def apply_priority(self, ticket: Ticket) -> None:
        ticket.priority = self.strategy.calculate_priority(ticket)
        print(f"[Strategy] Priority for ticket #{ticket.ticket_id}: {ticket.priority}")