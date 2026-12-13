from phase_01.chapter_002.classifiers.rule_based import RuleBasedClassifier
from phase_01.chapter_002.classifiers.mock_llm import MockLLMClassifier
from phase_01.chapter_002.services.ticket_service import TicketService
from src.phase_01.chapter_002 import 


def main():

    # Different LLM providers have different APIs. By defining a common interface, your application can work with multiple providers without depending directly on their individual implementations.

    # We can implement the clasify method with two different type of implementation, that we can call based on a condition

    # rule based classification passed ()
    tickets = [
        "Customer cannot login",
        "Payment transaction failed",
        "Customer cannot login after database failure",
        "Security incident reported",
        "Unable to send email"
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
