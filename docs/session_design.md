# Session Management Design

## 1. Overview

Universal Domain Agent supports persistent conversation sessions so users can continue previous research conversations.

The Session Manager handles conversation history and saved usage information.

## 2. Session Identification

Each new conversation receives a unique session ID generated using Python's UUID functionality.

## 3. Session Storage

Sessions are stored as individual JSON files inside the `sessions` directory.

Example:

`sessions/<session_id>.json`

The system persists conversation messages and associated usage information.

## 4. Session Operations

The SessionManager provides these operations:

- `save_session()` – Saves conversation messages and usage information.
- `load_session()` – Restores an existing conversation.
- `list_sessions()` – Lists available session IDs.
- `load_usage()` – Restores saved usage information for a session.

## 5. Persistence Workflow

1. A new agent instance creates or receives a session ID.
2. Existing conversation messages are loaded.
3. Previously saved usage totals are restored.
4. New user and assistant messages are added during execution.
5. The updated conversation and usage information are saved after a successful response.
6. A later agent instance can restore the conversation and usage totals using the same session ID.

## 6. Data Format

The prototype uses JSON for readable, file-based persistence.

This approach is suitable for a local demonstration and makes session data easy to inspect.

## 7. Error Handling

The agent maintains a snapshot of its original conversation messages before processing a request.

If an exception occurs, the in-memory conversation is restored to its previous state.

## 8. Limitations and Future Improvements

The current implementation uses local JSON files rather than a production database.

Recommended improvements include:

- Database-backed session storage.
- Session expiration and retention policies.
- Encryption of stored conversation data.
- User-level session access controls.
- Backup and recovery procedures.
- Safe concurrent session updates.
