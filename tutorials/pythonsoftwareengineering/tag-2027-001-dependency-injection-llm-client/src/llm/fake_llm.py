from src.llm.base_llm import BaseLLM


class SimulatedFakeLLM(BaseLLM):
    """
    SimulatedFakeLLM is a concrete implementation of the BaseLLM abstract class.
    It simulates the behavior of a fake LLM for demonstration purposes.

    This class provides a simple implementation of the `generate` method, which takes a prompt
    as input and returns a simulated generated string as output.

    Note:
    - SimulatedFake LLM can be instantiated and used to generate text based on prompts.
    - The `generate` method in this class overrides the abstract method defined in BaseLLM.
    """

    def __init__(self, response: str):
        """Initializes the SimulatedFakeLLM instance with a predefined response."""
        self.response = response

    def generate(self, prompt: str) -> str:
        """Generates simulated text based on the given prompt.
        This method provides a simple simulation of text generation for demonstration purposes.
        Args:
            prompt (str): The input prompt for text generation.
        Returns:
            str: The simulated generated text based on the input prompt.
        """
        # Fake LLM Geneate the simulated reponse for a given prompt
        return self.response
