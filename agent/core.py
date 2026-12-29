
import json
from typing import Any
from uuid import uuid4

from config import settings
from agent.prompts import SYSTEM_PROMPT
from providers.factory import get_provider
from sessions.manager import SessionManager
from spend_controls.cost_tracker import CostTracker
from spend_controls.budget_guard import BudgetGuard
from tools.registry import ToolRegistry
from metrics.usage_report import UsageReport


class ResearchAgent:
    """AI Research Agent with automatic tool calling."""

    def __init__(self, session_id: str | None = None):
        self.provider = get_provider()
        self.session_manager = SessionManager()
        self.tool_registry = ToolRegistry()

        self.session_id = session_id or str(uuid4())

        self.messages: list[dict[str, Any]] = (
            self.session_manager.load_session(self.session_id)
        )

        self.cost_tracker = CostTracker()
        self.budget_guard = BudgetGuard()
        self.usage_report = UsageReport()

        # Restore accumulated usage and cost from saved session.
        saved_usage = self.session_manager.load_usage(
            self.session_id
        )

        self.cost_tracker.total_input_tokens = saved_usage.get(
            "total_input_tokens", 0
        )

        self.cost_tracker.total_output_tokens = saved_usage.get(
            "total_output_tokens", 0
        )

        self.cost_tracker.total_cost = saved_usage.get(
            "total_cost", 0.0
        )

        self.session_cost = self.cost_tracker.total_cost

    def chat(self, user_message: str) -> dict[str, Any]:
        """Generate a response and execute requested tools."""

        if not user_message.strip():
            raise ValueError("Message cannot be empty.")

        self.budget_guard.check_budget(
            run_cost=0.0,
            session_cost=self.session_cost
        )

        # Preserve original conversation for error recovery.
        original_messages = list(self.messages)

        self.messages.append({
            "role": "user",
            "content": user_message
        })

        total_tool_calls = 0
        total_input_tokens = 0
        total_output_tokens = 0
        tool_results = []

        try:
            for _ in range(settings.MAX_TOOL_CALLS + 1):

                # Estimate possible request cost.
                estimated_request_cost = (
                    self.cost_tracker.calculate_cost(
                        input_tokens=max(
                            1000,
                            len(json.dumps(self.messages)) // 3
                        ),
                        output_tokens=settings.MAX_TOKENS
                    )
                )

                # Check budget before provider request.
                self.budget_guard.check_before_request(
                    estimated_run_cost=estimated_request_cost,
                    session_cost=self.session_cost
                )

                response = self.provider.generate_response(
                    messages=self.messages,
                    system_prompt=SYSTEM_PROMPT,
                    max_tokens=settings.MAX_TOKENS,
                    temperature=settings.TEMPERATURE,
                    tools=self.tool_registry.get_tool_schemas()
                )

                usage = response.get("usage", {})

                total_input_tokens += usage.get(
                    "input_tokens", 0
                )

                total_output_tokens += usage.get(
                    "output_tokens", 0
                )

                tool_calls = response.get("tool_calls", [])

                if not tool_calls:
                    final_content = response.get("content", "")
                    break

                if (
                    total_tool_calls + len(tool_calls)
                    > settings.MAX_TOOL_CALLS
                ):
                    raise PermissionError(
                        "Maximum tool calls per run exceeded."
                    )

                assistant_message = {
                    "role": "assistant",
                    "content": response.get("content") or None,
                    "tool_calls": [
                        {
                            "id": call["id"],
                            "type": "function",
                            "function": {
                                "name": call["name"],
                                "arguments": call["arguments"]
                            }
                        }
                        for call in tool_calls
                    ]
                }

                self.messages.append(assistant_message)

                for call in tool_calls:

                    tool_name = call["name"]

                    try:
                        arguments = json.loads(
                            call["arguments"]
                        )

                        result = self.tool_registry.execute(
                            tool_name,
                            **arguments
                        )

                    except Exception as error:
                        result = {
                            "success": False,
                            "error": str(error)
                        }

                    total_tool_calls += 1

                    tool_results.append({
                        "tool": tool_name,
                        "result": result
                    })

                    self.messages.append({
                        "role": "tool",
                        "tool_call_id": call["id"],
                        "content": json.dumps(result)
                    })

            else:
                raise RuntimeError(
                    "Maximum agent iterations reached."
                )

            # Record API usage and estimated cost.
            cost_data = self.cost_tracker.record_usage(
                input_tokens=total_input_tokens,
                output_tokens=total_output_tokens
            )

            run_cost = cost_data["cost"]
            self.session_cost += run_cost

            self.budget_guard.check_budget(
                run_cost=run_cost,
                session_cost=self.session_cost
            )

            self.messages.append({
                "role": "assistant",
                "content": final_content
            })

            # Save conversation and accumulated usage.
            self.session_manager.save_session(
                self.session_id,
                self.messages,
                usage=self.cost_tracker.get_summary()
            )

            # Automatically generate usage report.
            self.usage_report.generate(
                self.cost_tracker.get_summary()
            )

            return {
                "provider": self.provider.get_provider_name(),
                "model": self.provider.model,
                "content": final_content,
                "tool_calls_count": total_tool_calls,
                "tool_results": tool_results,
                "usage": {
                    "input_tokens": total_input_tokens,
                    "output_tokens": total_output_tokens,
                    "total_tokens": (
                        total_input_tokens + total_output_tokens
                    )
                },
                "cost_report": cost_data
            }

        except Exception:
            # Restore original conversation after failure.
            self.messages = original_messages
            raise

    def execute_tool(
        self,
        tool_name: str,
        **kwargs
    ) -> dict:
        """Manually execute an approved tool."""

        return self.tool_registry.execute(
            tool_name,
            **kwargs
        )

    def reset_conversation(self):
        """Clear conversation history and reset tracking."""

        self.messages.clear()
        self.session_cost = 0.0
        self.cost_tracker = CostTracker()

        self.session_manager.save_session(
            self.session_id,
            self.messages,
            usage=self.cost_tracker.get_summary()
        )

        # Generate report reflecting the reset usage.
        self.usage_report.generate(
            self.cost_tracker.get_summary()
        )
