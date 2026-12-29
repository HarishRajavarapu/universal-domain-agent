from sessions.manager import SessionManager


def test_session_save_and_load():
    manager = SessionManager()

    session_id = "pytest_session_test"

    messages = [
        {
            "role": "user",
            "content": "What is an AI agent?"
        },
        {
            "role": "assistant",
            "content": "An AI agent is a system that can perform tasks."
        }
    ]

    manager.save_session(session_id, messages)

    loaded_messages = manager.load_session(session_id)

    assert loaded_messages == messages

    print("Session save and load test passed.")


def test_session_listing():
    manager = SessionManager()

    sessions = manager.list_sessions()

    assert isinstance(sessions, list)

    print("Session listing test passed.")


if __name__ == "__main__":
    test_session_save_and_load()
    test_session_listing()