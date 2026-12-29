# Session Management Design

## 1. Overview

The agent supports persistent conversation sessions so users can continue previous research conversations.

## 2. Session Identification

Each new conversation receives a unique session ID generated using Python's UUID functionality.

## 3. Session Storage

Sessions are stored as individual JSON files inside the `sessions` directory.

Example:

`sessions/<session_id>.json`

Each session contains:

- Session ID
- Last updated timestamp
- Conversation messages

## 4. Session Operations

The SessionManager provides three operations:

- `save_session()` – Saves conversation messages.
- `load_session()` – Restores an existing conversation.
- `list_sessions()` – Lists available session IDs.

## 5. Persistence Workflow

1. A new agent instance creates or receives a session ID.
2. Existing messages are loaded from the session file.
3. New user and assistant messages are added.
4. The updated conversation is saved after a successful response.
5. A later agent instance can restore the conversation using the same session ID.

## 6. Data Format

Sessions use JSON for simple, readable, file-based persistence.

## 7. Limitations

Current session persistence stores conversation messages. Session-level spending totals are not yet persisted across application restarts.