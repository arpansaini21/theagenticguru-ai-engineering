from llm.simulated_claude_llm import SimulatedClaudeLLM
from llm.simulated_openai_llm import SimulatedOpenAILLM
from src.service.ticket_service import TicketService


def main() -> None:
    """Main function to demonstrate the usage of the TicketService with different LLM clients.
    Initialize and connect application components

    These results demonstrate architectural compatibility, not the classification accuracy of actual OpenAI or Claude models.

    """

    issue_description = "My network connection is not working."

    # Create an instance of the LLM Clients, which provides defferent functionality for different LLMs, and can be used to generate text based on prompts.
    llm_clients = {"OpenAI": SimulatedOpenAILLM(), "Claude": SimulatedClaudeLLM()}

    for provider, llm_client in llm_clients.items():
        print(f"\nUsing {provider} LLM Client:")

        # Inject the LLM client into the TicketService
        ticket_service = TicketService(llm_client)

        # Classify the issue based on its description
        classification = ticket_service.classify_issue(issue_description)

        print(f"Issue Description: {issue_description}")
        print(f"Classification: {classification}")


if __name__ == "__main__":
    main()
