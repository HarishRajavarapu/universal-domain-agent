import pytest

from governance.policy import GovernancePolicy


def test_approved_provider():
    assert GovernancePolicy.check_provider("groq") is True


def test_unapproved_provider():
    assert GovernancePolicy.check_provider("claude") is False


def test_approved_model():
    assert GovernancePolicy.check_model(
        "openai/gpt-oss-20b"
    ) is True


def test_unapproved_model():
    assert GovernancePolicy.check_model(
        "unapproved-model"
    ) is False


def test_approved_tools():
    assert GovernancePolicy.check_tool("web_search") is True
    assert GovernancePolicy.check_tool("calculate") is True


def test_unapproved_tool():
    assert GovernancePolicy.check_tool("delete_database") is False


def test_invalid_configuration():
    with pytest.raises(PermissionError):
        GovernancePolicy.validate_configuration(
            provider="claude",
            model="unapproved-model"
        )