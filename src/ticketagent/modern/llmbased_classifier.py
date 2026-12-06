from ticketagent.modern.ticket_classifier import TicketClassification


class LlmBasedClassification(TicketClassification):

    def classify(self, description: str) -> str:
        print("LLM based classification")
        if "login" in description.lower():
            return "Identity Team"
        return "General Support"
