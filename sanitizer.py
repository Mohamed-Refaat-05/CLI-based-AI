import ast

def sanitize_code(source_code: str) -> str:
    tree = ast.parse(source_code)

    for node in ast.walk(tree):
        if isinstance(node, (ast.Expr, ast.Str)):
            if hasattr(node, 'value') and isinstance(node.value, str):
                node.value = ""

    sanitized = ast.unparse(tree)
    return sanitized