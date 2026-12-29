from config import settings
from providers.base import BaseProvider
from providers.groq_provider import GroqProvider
from governance.policy import GovernancePolicy


def get_provider() -> BaseProvider:
    """Return an approved AI provider."""

    provider_name = settings.AI_PROVIDER.lower()

    if provider_name == "groq":
        provider = GroqProvider()

    elif provider_name == "claude":
        raise NotImplementedError(
            "Claude provider has not been implemented yet."
        )

    else:
        raise ValueError(
            f"Unsupported provider: {provider_name}"
        )

    GovernancePolicy.validate_configuration(
        provider=provider.get_provider_name(),
        model=provider.model
    )

    return provider