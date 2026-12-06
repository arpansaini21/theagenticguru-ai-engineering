from ticketagent.modern.ticket_classifier import TicketClassification


class TicketBasedClassification(TicketClassification):

    def classify(self, description: str) -> str:
        print("Ticket based classification")
        if "login" in description.lower():
            return "Identity Team"
        return "General Support"
