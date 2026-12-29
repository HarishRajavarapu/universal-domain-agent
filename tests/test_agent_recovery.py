
from unittest.mock import MagicMock, patch

import pytest

from agent.core import ResearchAgent


def test_agent_restores_messages_after_provider_failure():
    """A failed provider request must not leave partial messages."""

    existing_messages = [
        {
            "role": "user",
            "content": "Previous question"
        },
        {
            "role": "assistant",
            "content": "Previous answer"
        }
    ]

    with patch(
        "agent.core.get_provider"
    ) as mock_get_provider:

        mock_provider = MagicMock()
        mock_provider.get_provider_name.return_value = "groq"
        mock_provider.model = "openai/gpt-oss-20b"

        mock_provider.generate_response.side_effect = RuntimeError(
            "Simulated provider failure"
        )

        mock_get_provider.return_value = mock_provider

        with patch(
            "agent.core.SessionManager"
        ) as mock_session_manager:

            manager = mock_session_manager.return_value
            manager.load_session.return_value = existing_messages
            manager.load_usage.return_value = {
                "total_input_tokens": 0,
                "total_output_tokens": 0,
                "total_cost": 0.0
            }

            agent = ResearchAgent(session_id="recovery_test")

            original_messages = list(agent.messages)

            with pytest.raises(
                RuntimeError,
                match="Simulated provider failure"
            ):
                agent.chat("This request should fail")

            assert agent.messages == original_messages
            assert len(agent.messages) == 2
