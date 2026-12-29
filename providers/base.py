
from abc import ABC, abstractmethod
from typing import Any


class BaseProvider(ABC):
    """Common interface for all AI providers."""

    @abstractmethod
    def generate_response(
        self,
        messages: list[dict[str, Any]],
        system_prompt: str,
        max_tokens: int,
        temperature: float,
    ) -> dict[str, Any]:
        """
        Generate an AI response.

        Every provider must implement this method.
        """
        pass

    @abstractmethod
    def get_provider_name(self) -> str:
        """Return the provider name."""
        pass
