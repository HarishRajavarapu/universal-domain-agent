from tools.registry import ToolRegistry


registry = ToolRegistry()

try:
    registry.execute("delete_database")
except PermissionError:
    print("Unauthorized tool blocked successfully.")

print("Audit log:")
print(registry.get_audit_log())