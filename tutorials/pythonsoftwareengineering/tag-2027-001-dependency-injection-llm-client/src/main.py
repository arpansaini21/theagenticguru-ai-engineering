from typing import Protocol


class LLMClient(Protocol):
    def complete(self, prompt: str) -> str: ...


def ask(client: LLMClient, question: str) -> str:
    if not question.strip():
        raise ValueError("A question is required")
    return client.complete(question.strip())


class EchoClient:
    def complete(self, prompt: str) -> str:
        return f"Echo: {prompt}"


if __name__ == "__main__":
    print(ask(EchoClient(), "What is dependency injection?"))
