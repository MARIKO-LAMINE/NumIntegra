import time
import numpy as np
from scipy.integrate import simpson as scipy_simpson, trapezoid as scipy_trapezoid
from typing import Callable


def _err(value: float, exact: float | None) -> tuple[float, float | None]:
    if exact is None:
        return 0.0, None
    err_abs = abs(value - exact)
    err_rel = (err_abs / abs(exact) * 100) if exact != 0 else None
    return err_abs, err_rel


def rectangle_gauche(f: Callable, a: float, b: float, n: int, exact: float | None) -> dict:
    t0 = time.perf_counter()
    h = (b - a) / n
    x = np.linspace(a, a + h * (n - 1), n)
    value = float(h * np.sum(f(x)))
    ms = (time.perf_counter() - t0) * 1000
    ea, er = _err(value, exact)
    return {"value": value, "error_abs": ea, "error_rel": er, "time_ms": round(ms, 3)}


def rectangle_droit(f: Callable, a: float, b: float, n: int, exact: float | None) -> dict:
    t0 = time.perf_counter()
    h = (b - a) / n
    x = np.linspace(a + h, b, n)
    value = float(h * np.sum(f(x)))
    ms = (time.perf_counter() - t0) * 1000
    ea, er = _err(value, exact)
    return {"value": value, "error_abs": ea, "error_rel": er, "time_ms": round(ms, 3)}


def milieu(f: Callable, a: float, b: float, n: int, exact: float | None) -> dict:
    t0 = time.perf_counter()
    h = (b - a) / n
    x = np.linspace(a + h / 2, b - h / 2, n)
    value = float(h * np.sum(f(x)))
    ms = (time.perf_counter() - t0) * 1000
    ea, er = _err(value, exact)
    return {"value": value, "error_abs": ea, "error_rel": er, "time_ms": round(ms, 3)}


def trapeze(f: Callable, a: float, b: float, n: int, exact: float | None) -> dict:
    t0 = time.perf_counter()
    x = np.linspace(a, b, n + 1)
    y = f(x)
    value = float(scipy_trapezoid(y, x))
    ms = (time.perf_counter() - t0) * 1000
    ea, er = _err(value, exact)
    return {"value": value, "error_abs": ea, "error_rel": er, "time_ms": round(ms, 3)}


def simpson(f: Callable, a: float, b: float, n: int, exact: float | None) -> dict:
    # n doit être pair
    if n % 2 != 0:
        n += 1
    t0 = time.perf_counter()
    x = np.linspace(a, b, n + 1)
    y = f(x)
    value = float(scipy_simpson(y, x=x))
    ms = (time.perf_counter() - t0) * 1000
    ea, er = _err(value, exact)
    return {"value": value, "error_abs": ea, "error_rel": er, "time_ms": round(ms, 3)}


def simpson38(f: Callable, a: float, b: float, n: int, exact: float | None) -> dict:
    # n doit être multiple de 3
    n = n - (n % 3) if n % 3 != 0 else n
    if n < 3:
        n = 3
    t0 = time.perf_counter()
    h = (b - a) / n
    x = np.linspace(a, b, n + 1)
    y = f(x)
    # Coefficients Simpson 3/8 : 1, 3, 3, 2, 3, 3, 2, ..., 3, 3, 1
    coeffs = np.ones(n + 1)
    coeffs[1:-1:3] = 3
    coeffs[2:-1:3] = 3
    coeffs[3:-1:3] = 2
    value = float(3 * h / 8 * np.dot(coeffs, y))
    ms = (time.perf_counter() - t0) * 1000
    ea, er = _err(value, exact)
    return {"value": value, "error_abs": ea, "error_rel": er, "time_ms": round(ms, 3)}


def gauss(f: Callable, a: float, b: float, n: int, exact: float | None) -> dict:
    # Limiter n pour éviter les temps de calcul excessifs
    n_nodes = min(n, 500)
    t0 = time.perf_counter()
    nodes, weights = np.polynomial.legendre.leggauss(n_nodes)
    # Changement de variable : [-1, 1] -> [a, b]
    x_transformed = 0.5 * (b - a) * nodes + 0.5 * (a + b)
    value = float(0.5 * (b - a) * np.dot(weights, f(x_transformed)))
    ms = (time.perf_counter() - t0) * 1000
    ea, er = _err(value, exact)
    return {"value": value, "error_abs": ea, "error_rel": er, "time_ms": round(ms, 3)}


METHODS = {
    "rectangle_gauche": rectangle_gauche,
    "rectangle_droit":  rectangle_droit,
    "milieu":           milieu,
    "trapeze":          trapeze,
    "simpson":          simpson,
    "simpson38":        simpson38,
    "gauss":            gauss,
}


def run_all(f: Callable, a: float, b: float, n: int,
            selected: list[str], exact: float | None) -> dict:
    results = {}
    for name in selected:
        if name in METHODS:
            try:
                results[name] = METHODS[name](f, a, b, n, exact)
            except Exception as e:
                results[name] = {"value": float("nan"), "error_abs": float("nan"),
                                 "error_rel": None, "time_ms": 0.0, "error": str(e)}
    return results
