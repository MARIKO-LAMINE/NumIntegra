import sympy as sp
from typing import Callable


_x = sp.Symbol("x")

_ALLOWED_NAMES = {
    "x": _x,
    "sin": sp.sin, "cos": sp.cos, "tan": sp.tan,
    "asin": sp.asin, "acos": sp.acos, "atan": sp.atan,
    "exp": sp.exp, "log": sp.log, "ln": sp.log,
    "sqrt": sp.sqrt, "abs": sp.Abs,
    "pi": sp.pi, "e": sp.E,
}


def parse(expr_str: str) -> sp.Expr:
    """Parse une expression Python/SymPy en expression symbolique sécurisée."""
    expr_str = expr_str.strip().lower()
    try:
        expr = sp.sympify(expr_str, locals=_ALLOWED_NAMES, evaluate=True)
    except Exception as e:
        raise ValueError(f"Expression invalide : {e}")
    if expr.has(sp.Symbol) and not expr.free_symbols.issubset({_x}):
        extra = expr.free_symbols - {_x}
        raise ValueError(f"Variables non autorisees : {extra}")
    return expr


def to_latex(expr: sp.Expr) -> str:
    return sp.latex(expr)


def to_numpy_func(expr: sp.Expr) -> Callable:
    """Convertit une expression SymPy en fonction NumPy vectorisée."""
    return sp.lambdify(_x, expr, modules=["numpy"])


def exact_integral(expr: sp.Expr, a: float, b: float) -> float | None:
    """Calcule la valeur exacte de l'intégrale via SymPy. Retourne None si impossible."""
    try:
        antiderivative = sp.integrate(expr, _x)
        if antiderivative.has(sp.Integral):
            return None
        val = float(antiderivative.subs(_x, b) - antiderivative.subs(_x, a))
        return val
    except Exception:
        return None


def exact_derivative(expr: sp.Expr, x0: float) -> float | None:
    """Calcule la valeur exacte de f'(x0) via SymPy."""
    try:
        deriv = sp.diff(expr, _x)
        val = float(deriv.subs(_x, x0))
        return val
    except Exception:
        return None


def derivative_expr(expr: sp.Expr) -> sp.Expr | None:
    """Retourne l'expression symbolique de f'(x)."""
    try:
        return sp.diff(expr, _x)
    except Exception:
        return None
