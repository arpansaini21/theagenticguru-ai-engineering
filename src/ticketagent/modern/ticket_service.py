# Ticket service is an example of Dependency Injection, where it depends on external classification object, where we
# pass the reference of abstraction class. which allow to pass on all the interface into this class.

from ticketagent.modern.ticket_classifier import TicketClassification


class TicketService:
    def __init__(self, classifier: TicketClassification):
        self.classifier = classifier

    def assign_ticket(self, description: str) -> str:
        return self.classifier.classify(description)

