import ast
import operator

# Supported operators
ops = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod,
}

def eval_expr(expr):
    """
    Safely evaluate a math expression.
    """
    def _eval(node):
        if isinstance(node, ast.Num):  # numbers
            return node.n
        elif isinstance(node, ast.BinOp):  # binary operations
            return ops[type(node.op)](_eval(node.left), _eval(node.right))
        else:
            raise ValueError("Unsupported expression")
    
    node = ast.parse(expr, mode='eval').body
    return _eval(node)

def main():
    user_input = input("Enter a mathematical expression (e.g., 2 + 2): ")
    try:
        result = eval_expr(user_input)
        print(f"The result is: {result}")
    except Exception as e:
        print(f"Error in calculation: {e}")

main()
  
