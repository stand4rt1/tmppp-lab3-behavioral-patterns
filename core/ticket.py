from dataclasses import dataclass, field


@dataclass
class Ticket:
    ticket_id: int
    title: str
    description: str
    category: str
    owner: str
    priority: str = "Undefined"
    assignee: str = "Unassigned"
    status: str = "New"
    observers: list = field(default_factory=list)

    def get_info(self) -> str:
        return (
            f"Ticket #{self.ticket_id}\n"
            f"Title: {self.title}\n"
            f"Description: {self.description}\n"
            f"Category: {self.category}\n"
            f"Owner: {self.owner}\n"
            f"Priority: {self.priority}\n"
            f"Assignee: {self.assignee}\n"
            f"Status: {self.status}"
        )