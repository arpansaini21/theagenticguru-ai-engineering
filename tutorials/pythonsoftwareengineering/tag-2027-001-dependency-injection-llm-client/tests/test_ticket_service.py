from unittest.mock import Mock

import pytest

from src.llm.base_llm import BaseLLM
from src.llm.fake_llm import SimulatedFakeLLM
from src.service.ticket_service import TicketService


@pytest.mark.parametrize(
    "issue_description, llm_response, expected",
    [
        (
            "Internet not working",
            "Network connection failure",
            "Network Issue",
        ),
        (
            "Application keeps crashing",
            "Software failure",
            "Software Issue",
        ),
        (
            "Laptop will not start",
            "Hardware failure",
            "Hardware Issue",
        ),
        (
            "Need help resetting password",
            "Password reset request",
            "General Inquiry",
        ),
        (
            "Connection interrupted",
            "NETWORK FAILURE",
            "Network Issue",
        ),
        (
            "No details provided",
            "",
            "General Inquiry",
        ),
    ],
)
def test_classify_issue(
    issue_description: str,
    llm_response: str,
    expected: str,
) -> None:
    """
    Test the classify_issue method of the TicketService class using a simulated fake LLM.
    This test uses parameterization to test various issue descriptions and their corresponding
    expected classifications based on the simulated LLM responses."""

    # Arrange
    llm_client = SimulatedFakeLLM(llm_response)
    ticket_service = TicketService(llm_client)

    # Act
    actual = ticket_service.classify_issue(issue_description)

    # Assert
    assert actual == expected


def test_llm_receives_ticket_description():
    """Test that the LLM receives the correct ticket description."""

    # create a mock LLM client, that return the response "Network Failure" when the generate method is called
    llm_client = Mock(spec=BaseLLM)

    # llm_llient generate method return network failure
    llm_client.generate.return_value = "Network failure"

    # TicketService instance when called with any prompt, the mock llm_client will return
    # "Network Failure" as the response.
    # This simulates the behavior of an LLM client without needing to rely on an actual implementation.
    ticket_service = TicketService(llm_client)
    issue_description = "My internet is not working."

    # actual values will be Network Issue
    actual = ticket_service.classify_issue(issue_description)

    # Assert will be passed
    assert actual == "Network Issue"

    llm_client.generate.assert_called_once_with(issue_description)
