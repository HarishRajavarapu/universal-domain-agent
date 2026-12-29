
from config import settings


class BudgetGuard:
    """Enforce per-run and per-session spending limits."""

    def __init__(self):
        self.max_cost_per_run = settings.MAX_COST_PER_RUN
        self.max_cost_per_session = settings.MAX_COST_PER_SESSION

    def check_budget(
        self,
        run_cost: float,
        session_cost: float
    ) -> bool:
        """Check whether spending is within configured limits."""

        if run_cost < 0 or session_cost < 0:
            raise ValueError("Cost values cannot be negative.")

        if run_cost >= self.max_cost_per_run:
            raise PermissionError(
                "Maximum cost per run reached."
            )

        if session_cost >= self.max_cost_per_session:
            raise PermissionError(
                "Maximum cost per session reached."
            )

        return True

    def check_before_request(
        self,
        estimated_run_cost: float,
        session_cost: float
    ) -> bool:
        """Check estimated spending before an API request."""

        if estimated_run_cost < 0 or session_cost < 0:
            raise ValueError("Estimated costs cannot be negative.")

        if estimated_run_cost >= self.max_cost_per_run:
            raise PermissionError(
                "Estimated run cost exceeds the configured limit."
            )

        if session_cost + estimated_run_cost >= self.max_cost_per_session:
            raise PermissionError(
                "Estimated request would exceed the session budget."
            )

        return True
