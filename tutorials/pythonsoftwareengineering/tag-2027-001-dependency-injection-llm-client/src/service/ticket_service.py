from llm.base_llm import BaseLLM


class TicketService:
    """Service class that uses an LLM client to classify tickets based on their descriptions.
    This class demonstrates dependency injection by accepting an LLM client as a parameter in
    its constructor.
    Attributes:
        llm_client (BaseLLM): An instance of a class that implements the BaseLLM interface.
    """

    def __init__(self, llm_client: BaseLLM):
        self.llm_client = llm_client

    def classify_issue(self, issue_description: str) -> str:
        # Use the LLM client to generate a ticket summary
        summary = self.llm_client.generate(issue_description)
        # Here you would normally save the ticket to a database or perform other actions

        if "network" in summary.lower():
            return "Network Issue"
        elif "software" in summary.lower():
            return "Software Issue"
        elif "hardware" in summary.lower():
            return "Hardware Issue"
        else:
            return "General Inquiry"
