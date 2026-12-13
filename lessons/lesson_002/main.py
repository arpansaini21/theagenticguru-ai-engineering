
from lessons.lesson_002.src.factory import ClassifierFactory
from lessons.lesson_002.src.services.ticket_service import TicketService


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
