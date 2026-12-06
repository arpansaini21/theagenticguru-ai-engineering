from abc import ABC, abstractmethod


class TicketClassification(ABC):

    @abstractmethod
    def classify(self, description: str) -> str:
        pass
