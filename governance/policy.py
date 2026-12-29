class GovernancePolicy:
    """Define approved models and tools for the agent."""

    ALLOWED_PROVIDERS = [
        "groq"
    ]

    ALLOWED_MODELS = [
        "openai/gpt-oss-20b"
    ]

    ALLOWED_TOOLS = [
        "web_search",
        "calculate"
    ]

    @classmethod
    def check_provider(cls, provider: str) -> bool:
        return provider in cls.ALLOWED_PROVIDERS

    @classmethod
    def check_model(cls, model: str) -> bool:
        return model in cls.ALLOWED_MODELS

    @classmethod
    def check_tool(cls, tool: str) -> bool:
        return tool in cls.ALLOWED_TOOLS

    @classmethod
    def validate_configuration(
        cls,
        provider: str,
        model: str
    ):
        if not cls.check_provider(provider):
            raise PermissionError(
                f"Provider '{provider}' is not approved."
            )

        if not cls.check_model(model):
            raise PermissionError(
                f"Model '{model}' is not approved."
            )

        return True