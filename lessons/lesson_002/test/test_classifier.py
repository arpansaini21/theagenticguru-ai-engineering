import pytest
from lessons.lesson_002.src.factory import ClassifierFactory
from lessons.lesson_002.src.services.ticket_service import TicketService

@pytest.mark.parametrize("strategy", ["rule", "mock_llm"])
def test_ticket_service(strategy):
    classifier = ClassifierFactory.create(strategy)
    service = TicketService(classifier)


    tickets = [
        "Customer cannot login",
        "Payment transaction failed",
        "Customer cannot login after database failure",
        "Security incident reported",
        "Unable to send email",
    ]

    expected_teams = {
        "Customer cannot login": "Identity Team",
        "Payment transaction failed": "Payments Team",
        "Customer cannot login after database failure": "Database Team" if strategy == "mock_llm" else "Identity Tea",
        "Security incident reported": "Security Team",
        "Unable to send email": "Messaging Team",
    }

    for ticket in tickets:
        print(f"Testing ticket: {ticket} with strategy: {strategy}")
        team = service.assign_ticket(ticket)
        assert team == expected_teams[ticket]