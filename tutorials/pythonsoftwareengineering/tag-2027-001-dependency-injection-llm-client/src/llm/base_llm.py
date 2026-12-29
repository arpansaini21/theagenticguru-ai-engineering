from abc import ABC, abstractmethod


class BaseLLM(ABC):
    '''
    BaseLLM is an abstract base class that defines the interface for LLMs (Large Language Models).
    It contains an abstract method `generate` that must be implemented by any subclass that inherits
    from BaseLLM.

    This method takes a prompt as input and returns a generated string as output.

    Every LLM implementation generate method that should provide it's own logic
    for generating text based on the given prompt.

    Note:
    - BaseLLM can't be instantiated directly. It serves as a blueprint for other LLM classes.
    - A Subclass can't be instantiated unless it implements the abstract method `generate`.
    - The method signature of `generate` must respect one defined in BaseLLM, including
      the input parameters and return type.

    '''

    @abstractmethod
    def generate(self, prompt: str) -> str:
        '''Abstract method to generate text based on the given prompt.
        This method must be implemented by any subclass that inherits from BaseLLM.
        Args:
            prompt (str): The input prompt for text generation.
        Returns:
            str: The generated text based on the input prompt.
        '''
        pass



