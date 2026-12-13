from .classifiers.base import TicketClassifier
from .classifiers.rule_based import RuleBasedClassifier
from .classifiers.mock_llm import MockLLMClassifier


class ClassifierFactory:

    @staticmethod
    def create(classifier_type: str) -> TicketClassifier:

        strategies = {"rule": RuleBasedClassifier, "mock_llm": MockLLMClassifier}

        if classifier_type not in strategies:
            raise ValueError(f"Unsupported classifier: {classifier_type}")

        return strategies[classifier_type]()
