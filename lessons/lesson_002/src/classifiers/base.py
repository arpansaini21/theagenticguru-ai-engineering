from abc import ABC, abstractmethod


class TicketClassifier(ABC):

    @abstractmethod
    def classify(self, description: str) -> str:
        pass

    @staticmethod
    def validate(description: str) -> None:
        if not isinstance(description, str):
            raise TypeError("Description must be a String")

        if not description.strip():
            raise ValueError("Descirption cannot be Empty")
