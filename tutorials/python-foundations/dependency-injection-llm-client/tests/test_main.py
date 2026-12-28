import unittest
from unittest.mock import Mock

from src.main import LLMClient, ask


class AskTests(unittest.TestCase):
    def test_forwards_trimmed_question(self):
        client = Mock(spec=LLMClient)
        client.complete.return_value = "Paris"
        self.assertEqual(ask(client, " Capital of France? "), "Paris")
        client.complete.assert_called_once_with("Capital of France?")

    def test_rejects_blank_question_before_calling_client(self):
        client = Mock(spec=LLMClient)
        with self.assertRaises(ValueError):
            ask(client, "  ")
        client.complete.assert_not_called()
