class CostTracker:
    """Track token usage and estimated API costs."""

    # Example pricing per million tokens.
    # Verify current Groq pricing before final submission.
    INPUT_COST_PER_MILLION = 0.10
    OUTPUT_COST_PER_MILLION = 0.50

    def __init__(self):
        self.total_input_tokens = 0
        self.total_output_tokens = 0
        self.total_cost = 0.0

    def calculate_cost(
        self,
        input_tokens: int,
        output_tokens: int
    ) -> float:

        input_cost = (
            input_tokens / 1_000_000
        ) * self.INPUT_COST_PER_MILLION

        output_cost = (
            output_tokens / 1_000_000
        ) * self.OUTPUT_COST_PER_MILLION

        return input_cost + output_cost

    def record_usage(
        self,
        input_tokens: int,
        output_tokens: int
    ) -> dict:

        cost = self.calculate_cost(
            input_tokens,
            output_tokens
        )

        self.total_input_tokens += input_tokens
        self.total_output_tokens += output_tokens
        self.total_cost += cost

        return {
            "input_tokens": input_tokens,
            "output_tokens": output_tokens,
            "total_tokens": input_tokens + output_tokens,
            "cost": round(cost, 8),
            "session_cost": round(self.total_cost, 8)
        }

    def get_summary(self) -> dict:
        return {
            "total_input_tokens": self.total_input_tokens,
            "total_output_tokens": self.total_output_tokens,
            "total_tokens": (
                self.total_input_tokens
                + self.total_output_tokens
            ),
            "total_cost": round(self.total_cost, 8)
        }