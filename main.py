from ticketagent.modern.rulebased_classifier import RuleBasedClassification
from ticketagent.modern.llmbased_classifier import LlmBasedClassification
from ticketagent.modern.ticket_service import TicketService


def main():

    # Different LLM providers have different APIs. By defining a common interface, your application can work with multiple providers without depending directly on their individual implementations.

    # We can implement the clasify method with two different type of implementation, that we can call based on a condition

    # rule based classification passed ()
    service = TicketService(RuleBasedClassification())
    print(service.assign_ticket("getting login issue"))

    # passing llm based classification
    service = TicketService(LlmBasedClassification())
    print(service.assign_ticket("getting login issue"))


if __name__ == "__main__":
    main()
