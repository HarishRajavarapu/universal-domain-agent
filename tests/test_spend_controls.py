import pytest

from spend_controls.cost_tracker import CostTracker
from spend_controls.budget_guard import BudgetGuard


def test_cost_calculation():
    tracker = CostTracker()

    cost = tracker.calculate_cost(
        input_tokens=1000,
        output_tokens=500
    )

    assert cost == pytest.approx(0.00035)


def test_usage_recording():
    tracker = CostTracker()

    result = tracker.record_usage(
        input_tokens=1000,
        output_tokens=500
    )

    assert result["total_tokens"] == 1500
    assert result["cost"] == pytest.approx(0.00035)


def test_budget_within_limit():
    guard = BudgetGuard()

    assert guard.check_budget(
        run_cost=0.001,
        session_cost=0.01
    ) is True


def test_run_budget_exceeded():
    guard = BudgetGuard()

    with pytest.raises(PermissionError):
        guard.check_budget(
            run_cost=0.02,
            session_cost=0.01
        )


def test_session_budget_exceeded():
    guard = BudgetGuard()

    with pytest.raises(PermissionError):
        guard.check_budget(
            run_cost=0.001,
            session_cost=0.06
        )
        