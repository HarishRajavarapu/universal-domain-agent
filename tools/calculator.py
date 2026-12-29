
import ast
import operator


# Only allow safe mathematical operations.
ALLOWED_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}


def calculate(expression: str) -> dict:
    """Safely evaluate a basic mathematical expression."""

    try:
        tree = ast.parse(expression, mode="eval")

        def evaluate(node):
            if isinstance(node, ast.Expression):
                return evaluate(node.body)

            if isinstance(node, ast.Constant):
                if type(node.value) in (int, float):
                    return node.value
                raise ValueError("Only numbers are allowed.")

            if isinstance(node, ast.BinOp):
                operation = ALLOWED_OPERATORS.get(type(node.op))

                if operation is None:
                    raise ValueError("Unsupported operation.")

                left = evaluate(node.left)
                right = evaluate(node.right)

                if isinstance(node.op, ast.Pow) and abs(right) > 10:
                    raise ValueError("Exponent is too large.")

                return operation(left, right)

            if isinstance(node, ast.UnaryOp):
                operation = ALLOWED_OPERATORS.get(type(node.op))

                if operation is None:
                    raise ValueError("Unsupported operation.")

                return operation(evaluate(node.operand))

            raise ValueError("Invalid mathematical expression.")

        result = evaluate(tree)

        if isinstance(result, (int, float)):
            if abs(result) > 1e100:
                raise ValueError("Result is too large.")

        return {
            "success": True,
            "expression": expression,
            "result": result
        }

    except Exception as error:
        return {
            "success": False,
            "error": str(error)
        }
