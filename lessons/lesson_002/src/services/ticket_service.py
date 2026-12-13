# Ticket service is an example of Dependency Injection, where it depends on external classification object, where we
# pass the reference of abstraction class. which allow to pass on all the interface into this class.

from src.phase_01.chapter_002.classifiers.base import TicketClassifier


class TicketService:

    def __init__(self, classifier: TicketClassifier):
        self.classifier = classifier

    def assign_ticket(self, description: str) -> str:
        return self.classifier.classify(description)
