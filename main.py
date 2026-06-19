from services.ticket_service import TicketService

from behavioral_patterns.strategy import (
    PriorityContext,
    CategoryPriorityStrategy,
    KeywordPriorityStrategy
)
from behavioral_patterns.observer import (
    TicketNotifier,
    EmailObserver,
    ManagerObserver
)
from behavioral_patterns.state import TicketStateContext
from behavioral_patterns.command import (
    CommandInvoker,
    AssignTicketCommand,
    CloseTicketCommand
)
from behavioral_patterns.chain import (
    CategoryValidationHandler,
    PriorityValidationHandler,
    AssignmentHandler,
    FinalProcessingHandler
)


def build_processing_chain():
    category_handler = CategoryValidationHandler()
    priority_handler = PriorityValidationHandler()
    assignment_handler = AssignmentHandler()
    final_handler = FinalProcessingHandler()

    category_handler.set_next(priority_handler).set_next(assignment_handler).set_next(final_handler)

    return category_handler


def main():
    print("=== Ticket System: Behavioral Patterns Lab ===\n")

    ticket_service = TicketService()

    notifier = TicketNotifier()
    notifier.attach(EmailObserver())
    notifier.attach(ManagerObserver())

    print("=== Creating Tickets ===")
    first_ticket = ticket_service.create_ticket(
        title="Cannot login to account",
        description="User is blocked and cannot access the internal portal.",
        category="IT / Access / Login Problems",
        owner="ilia"
    )

    second_ticket = ticket_service.create_ticket(
        title="Printer works slowly",
        description="The office printer is slow during document printing.",
        category="IT / Hardware / Printer Problems",
        owner="admin"
    )

    print("\n=== Strategy: Priority Calculation ===")
    priority_context = PriorityContext(KeywordPriorityStrategy())
    priority_context.apply_priority(first_ticket)

    priority_context.set_strategy(CategoryPriorityStrategy())
    priority_context.apply_priority(second_ticket)

    print("\n=== Chain of Responsibility: Ticket Processing ===")
    processing_chain = build_processing_chain()
    processing_chain.handle(first_ticket)
    processing_chain.handle(second_ticket)

    print("\n=== Observer: Status Notifications ===")
    notifier.notify(first_ticket, "Ticket processing has started.")
    notifier.notify(second_ticket, "Ticket processing has started.")

    print("\n=== State: Ticket Lifecycle ===")
    state_context = TicketStateContext()

    state_context.move_next(first_ticket)
    notifier.notify(first_ticket, f"Status changed to {first_ticket.status}.")

    state_context.move_next(first_ticket)
    notifier.notify(first_ticket, f"Status changed to {first_ticket.status}.")

    state_context.move_next(first_ticket)
    notifier.notify(first_ticket, f"Status changed to {first_ticket.status}.")

    print("\n=== Command: Ticket Actions ===")
    invoker = CommandInvoker()

    assign_command = AssignTicketCommand(
        ticket=second_ticket,
        assignee="Support Team Lead",
        notifier=notifier
    )

    close_command = CloseTicketCommand(
        ticket=second_ticket,
        notifier=notifier
    )

    invoker.execute_command(assign_command)
    invoker.execute_command(close_command)

    print("\n=== Final Tickets ===")
    for ticket in ticket_service.get_all_tickets():
        print(ticket.get_info())
        print()


if __name__ == "__main__":
    main()