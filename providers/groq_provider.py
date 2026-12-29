from groq import Groq
from typing import Any

from config import settings
from providers.base import BaseProvider


class GroqProvider(BaseProvider):
    """Groq API implementation with tool-calling support."""

    def __init__(self):
        if not settings.GROQ_API_KEY:
            raise ValueError(
                "GROQ_API_KEY is missing. Configure it in your .env file."
            )

        self.client = Groq(api_key=settings.GROQ_API_KEY)
        self.model = settings.GROQ_MODEL

    def generate_response(
        self,
        messages: list[dict[str, Any]],
        system_prompt: str,
        max_tokens: int,
        temperature: float,
        tools: list[dict] | None = None,
    ) -> dict[str, Any]:

        formatted_messages = [
            {"role": "system", "content": system_prompt}
        ]
        formatted_messages.extend(messages)

        request_args = {
            "model": self.model,
            "messages": formatted_messages,
            "max_completion_tokens": max_tokens,
            "temperature": temperature,
        }

        if tools:
            request_args["tools"] = tools
            request_args["tool_choice"] = "auto"

        response = self.client.chat.completions.create(
            **request_args
        )

        message = response.choices[0].message

        tool_calls = []

        if message.tool_calls:
            for tool_call in message.tool_calls:
                tool_calls.append({
                    "id": tool_call.id,
                    "name": tool_call.function.name,
                    "arguments": tool_call.function.arguments,
                })

        return {
            "provider": "groq",
            "model": self.model,
            "content": message.content or "",
            "tool_calls": tool_calls,
            "usage": {
                "input_tokens": response.usage.prompt_tokens,
                "output_tokens": response.usage.completion_tokens,
                "total_tokens": response.usage.total_tokens,
            },
            "finish_reason": response.choices[0].finish_reason,
        }

    def get_provider_name(self) -> str:
        return "groq"