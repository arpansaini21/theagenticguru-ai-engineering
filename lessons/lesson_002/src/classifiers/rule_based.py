from src.phase_01.chapter_002.classifiers.base import TicketClassifier


class RuleBasedClassifier(TicketClassifier):

    def __init__(self):
        super().__init__()
        self._rules = {
            "login": "Identity Team",
            "payment": "Payments Team",
            "network": "Infrastructure Team",
            "database": "Database Team",
            "security": "Security Team",
            "email": "Messaging Team",
        }

    def classify(self, description: str) -> str:
        self.validate(description=description)

        description = description.lower()

        for keyword, team in self._rules.items():
            if keyword in description:
                return team
        # if the keyword is not found then route to general support team
        return "General Support"
