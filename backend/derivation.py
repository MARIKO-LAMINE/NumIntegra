import time
import numpy as np
from typing import Callable


def _err(value: float, exact: float | None) -> float:
    if exact is None:
        return 0.0
    return abs(value - exact)


def forward(f: Callable, x0: float, h: float, exact: float | None) -> dict:
    t0 = time.perf_counter()
    value = float((f(x0 + h) - f(x0)) / h)
    ms = (time.perf_counter() - t0) * 1000
    return {"value": value, "error_abs": _err(value, exact), "time_ms": round(ms, 3)}


def backward(f: Callable, x0: float, h: float, exact: float | None) -> dict:
    t0 = time.perf_counter()
    value = float((f(x0) - f(x0 - h)) / h)
    ms = (time.perf_counter() - t0) * 1000
    return {"value": value, "error_abs": _err(value, exact), "time_ms": round(ms, 3)}


def central(f: Callable, x0: float, h: float, exact: float | None) -> dict:
    t0 = time.perf_counter()
    value = float((f(x0 + h) - f(x0 - h)) / (2 * h))
    ms = (time.perf_counter() - t0) * 1000
    return {"value": value, "error_abs": _err(value, exact), "time_ms": round(ms, 3)}


def order2(f: Callable, x0: float, h: float, exact: float | None) -> dict:
    """Dérivée seconde par différences centrales."""
    t0 = time.perf_counter()
    value = float((f(x0 + h) - 2 * f(x0) + f(x0 - h)) / h ** 2)
    ms = (time.perf_counter() - t0) * 1000
    return {"value": value, "error_abs": _err(value, exact), "time_ms": round(ms, 3)}


METHODS = {
    "forward":  forward,
    "backward": backward,
    "central":  central,
    "order2":   order2,
}


def run_all(f: Callable, x0: float, h: float,
            selected: list[str], exact: float | None) -> dict:
    results = {}
    for name in selected:
        if name in METHODS:
            try:
                results[name] = METHODS[name](f, x0, h, exact)
            except Exception as e:
                results[name] = {"value": float("nan"), "error_abs": float("nan"),
                                 "time_ms": 0.0, "error": str(e)}
    return results


def compute_derivative_curve(f: Callable, a: float, b: float,
                              h: float, n_points: int = 200) -> tuple[list, list]:
    """Calcule la courbe de la dérivée numérique (méthode centrale) sur [a, b]."""
    x_vals = np.linspace(a + h, b - h, n_points)
    dy_vals = (f(x_vals + h) - f(x_vals - h)) / (2 * h)
    return x_vals.tolist(), dy_vals.tolist()
