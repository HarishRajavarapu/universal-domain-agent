import json
from datetime import datetime, timezone
from pathlib import Path

from governance.policy import GovernancePolicy
from tools.calculator import calculate
from tools.web_search import web_search


class ToolRegistry:
    """Register, describe, execute, and persist tool audit records."""

    def __init__(self):
        self.tools = {
            "calculate": calculate,
            "web_search": web_search
        }

        self.audit_file = Path(__file__).resolve().parent.parent / "reports" / "audit_log.json"
        self.audit_file.parent.mkdir(parents=True, exist_ok=True)

        if self.audit_file.exists():
            try:
                self.audit_log = json.loads(
                    self.audit_file.read_text(encoding="utf-8")
                )
            except (json.JSONDecodeError, OSError):
                self.audit_log = []
        else:
            self.audit_log = []

    def list_tools(self) -> list[str]:
        return list(self.tools.keys())

    def get_tool_schemas(self) -> list[dict]:
        """Return tool definitions for Groq function calling."""

        return [
            {
                "type": "function",
                "function": {
                    "name": "calculate",
                    "description": "Perform mathematical calculations.",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "expression": {
                                "type": "string",
                                "description": "Mathematical expression."
                            }
                        },
                        "required": ["expression"]
                    }
                }
            },
            {
                "type": "function",
                "function": {
                    "name": "web_search",
                    "description": "Search the web for AI and technical research.",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "query": {
                                "type": "string",
                                "description": "Research search query."
                            },
                            "max_results": {
                                "type": "integer",
                                "description": "Maximum number of results.",
                                "default": 5
                            }
                        },
                        "required": ["query"]
                    }
                }
            }
        ]

    def _record_audit(self, tool_name: str, status: str, error=None):
        """Record and persist a tool execution event."""

        event = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "tool": tool_name,
            "status": status
        }

        if error:
            event["error"] = str(error)

        self.audit_log.append(event)

        self.audit_file.write_text(
            json.dumps(self.audit_log, indent=4),
            encoding="utf-8"
        )

    def execute(self, tool_name: str, **kwargs):
        """Execute an approved tool and record the action."""

        if not GovernancePolicy.check_tool(tool_name):
            self._record_audit(tool_name, "blocked")
            raise PermissionError(
                f"Tool '{tool_name}' is not approved."
            )

        tool = self.tools.get(tool_name)

        if tool is None:
            self._record_audit(tool_name, "not_found")
            raise ValueError(
                f"Tool '{tool_name}' does not exist."
            )

        try:
            result = tool(**kwargs)

            status = (
                "success" if result.get("success") else "failed"
            )

            self._record_audit(tool_name, status)
            return result

        except Exception as error:
            self._record_audit(tool_name, "failed", error)
            raise

    def get_audit_log(self) -> list[dict]:
        """Return recorded tool execution events."""

        return self.audit_log
    
    def get_audit_summary(self) -> dict:
        """Summarize tool execution activity."""

        total = len(self.audit_log)

        successful = sum(
            1 for event in self.audit_log
            if event["status"] == "success"
        )

        blocked = sum(
            1 for event in self.audit_log
            if event["status"] == "blocked"
        )

        failed = sum(
            1 for event in self.audit_log
            if event["status"] in ["failed", "not_found"]
        )

        return {
            "total_events": total,
            "successful": successful,
            "blocked": blocked,
            "failed": failed
        }