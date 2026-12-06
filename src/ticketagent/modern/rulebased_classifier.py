from ticketagent.modern.ticket_classifier import TicketClassification


class RuleBasedClassification(TicketClassification):

    def classify(self, description: str) -> str:
        print("Rule based classification")
        if "login" in description.lower():
            return "Identity Team"
        return "General Support"
