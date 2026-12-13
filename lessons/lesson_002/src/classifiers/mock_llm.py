from src.phase_01.chapter_002.classifiers.base import TicketClassifier
from src.phase_01.chapter_002.classifiers.rule_based import RuleBasedClassifier


class MockLLMClassifier(TicketClassifier):

    def __init__(self):
        super().__init__()
        self._fallback = RuleBasedClassifier()
        

    def classify(self, description: str) -> str:
        
        self.validate(description=description)
        description = description.lower()
        
        if 'database' in description:
            return 'Database Team'
        
        return self._fallback.classify(description=description)
        
