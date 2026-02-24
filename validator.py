import ast

def validate_code(source_code: str):
    try:
        tree = ast.parse(source_code)
    except SyntaxError:
        raise ValueError("Error: Validation Error.")

    functions = [node for node in tree.body if isinstance(node, ast.FunctionDef)]

    if len(functions) != 1:
        raise ValueError("Error: Error in lenth of functions.")