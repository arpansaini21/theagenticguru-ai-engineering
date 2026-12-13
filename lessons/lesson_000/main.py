import sys
from pathlib import Path

if not __package__:
    # Direct script execution starts with the chapter directory on the import path.
    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from src.phase_01.chapter_002.factory import ClassifierFactory
from src.phase_01.chapter_002.services.ticket_service import TicketService



def main():

    tickets = [
        "Customer cannot login",
        "Payment transaction failed",
        "Customer cannot login after database failure",
        "Security incident reported",
        "Unable to send email",
    ]

    for strategy in ["rule", "mock_llm"]:

        classifier = ClassifierFactory.create(strategy)

        service = TicketService(classifier)

        print(f"\nStrategy: {strategy}")

        for ticket in tickets:
            team = service.assign_ticket(ticket)
            print(f"{ticket} -> {team}")


if __name__ == "__main__":
    main()
