
from agent.core import ResearchAgent
from sessions.manager import SessionManager


def main():
    print("=" * 60)
    print(" UNIVERSAL DOMAIN-SPECIFIC AI AGENT")
    print(" Domain: AI Research & Technical Intelligence")
    print("=" * 60)

    session_manager = SessionManager()

    print("\nExisting sessions:")
    sessions = session_manager.list_sessions()

    if sessions:
        for index, session_id in enumerate(sessions, start=1):
            print(f"{index}. {session_id}")
    else:
        print("No previous sessions found.")

    print("\nEnter a session ID to resume an existing session.")
    print("Press Enter to start a new session.")

    session_id = input("\nSession ID: ").strip() or None

    try:
        agent = ResearchAgent(session_id=session_id)

        print("\nAgent initialized successfully.")
        print("Provider:", agent.provider.get_provider_name())
        print("Model:", agent.provider.model)
        print("Session:", agent.session_id)

        print("\nType your research question.")
        print("Commands: exit, quit\n")

        while True:
            user_message = input("You: ").strip()

            if user_message.lower() in ["exit", "quit"]:
                print("\nSession saved. Goodbye!")
                break

            if not user_message:
                print("Please enter a question.")
                continue

            try:
                result = agent.chat(user_message)

                print("\nAgent:")
                print(result["content"])

                print("\nExecution Details:")
                print("Tool calls:", result["tool_calls_count"])
                print("Input tokens:",
                      result["usage"]["input_tokens"])
                print("Output tokens:",
                      result["usage"]["output_tokens"])
                print("Estimated cost: $",
                      result["cost_report"]["cost"])

                if result["tool_results"]:
                    print("\nTool Results:")
                    for item in result["tool_results"]:
                        print("Tool:", item["tool"])
                        print("Result:", item["result"])

                print("\n" + "-" * 60)

            except Exception as error:
                print("\nAgent error:", error)

    except Exception as error:
        print("\nInitialization error:", error)


if __name__ == "__main__":
    main()
