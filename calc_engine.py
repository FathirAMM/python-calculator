"""Calculator logic with no GUI, so it can be tested.

The old app passed the typed text straight to Python's eval(), which runs
any Python code. safe_eval() only understands numbers and + - * / % ** ( ).
"""
import ast
import operator

_BIN_OPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
}
_UNARY_OPS = {ast.UAdd: operator.pos, ast.USub: operator.neg}
MAX_EXPONENT = 1000
MAX_LENGTH = 200


class CalcError(ValueError):
    """Raised when an expression can't be worked out."""


def _eval(node):
    if isinstance(node, ast.Expression):
        return _eval(node.body)
    if isinstance(node, ast.Constant) and type(node.value) in (int, float):
        return node.value
    if isinstance(node, ast.BinOp) and type(node.op) in _BIN_OPS:
        left, right = _eval(node.left), _eval(node.right)
        if isinstance(node.op, ast.Pow) and abs(right) > MAX_EXPONENT:
            raise CalcError("number too large")
        return _BIN_OPS[type(node.op)](left, right)
    if isinstance(node, ast.UnaryOp) and type(node.op) in _UNARY_OPS:
        return _UNARY_OPS[type(node.op)](_eval(node.operand))
    raise CalcError("unsupported input")


def safe_eval(expression):
    """Work out a simple arithmetic expression and return a number."""
    text = expression.replace("×", "*").replace("÷", "/").strip()
    if not text:
        raise CalcError("empty")
    if len(text) > MAX_LENGTH:
        raise CalcError("too long")
    try:
        tree = ast.parse(text, mode="eval")
    except SyntaxError as exc:
        raise CalcError("bad expression") from exc
    try:
        return _eval(tree)
    except ZeroDivisionError as exc:
        raise CalcError("cannot divide by zero") from exc
    except OverflowError as exc:
        raise CalcError("number too large") from exc


def format_number(value):
    """Show 4.0 as 4 and trim float noise such as 0.30000000000000004."""
    if isinstance(value, float):
        if value.is_integer() and abs(value) < 1e15:
            return str(int(value))
        return format(value, ".12g")
    return str(value)


class Calculator:
    """Holds what the user has typed, like the display of a real calculator."""

    def __init__(self):
        self.expression = ""
        self.just_evaluated = False

    def press(self, key):
        key = str(key)
        if self.just_evaluated and key not in "+-*/%":
            self.expression = ""  # typing a digit after = starts fresh
        self.just_evaluated = False
        self.expression += key
        return self.expression

    def backspace(self):
        self.just_evaluated = False
        self.expression = self.expression[:-1]
        return self.expression

    def clear(self):
        self.expression = ""
        self.just_evaluated = False
        return self.expression

    def equals(self):
        """Return the result text. On error, clear and return 'Error: ...'."""
        try:
            result = format_number(safe_eval(self.expression))
        except CalcError as exc:
            self.expression = ""
            self.just_evaluated = False
            return f"Error: {exc}"
        self.expression = result
        self.just_evaluated = True
        return result
