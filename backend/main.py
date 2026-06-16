import numpy as np
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from schemas import (
    IntegrateRequest, IntegrateResponse,
    DerivationRequest, DerivationResponse,
    ExampleItem,
)
import symbolic
import integration as integ
import derivation as deriv

app = FastAPI(
    title="NumIntegra API",
    description="API d'intégration et dérivation numérique — MARIKO Lamine",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)

EXAMPLES = [
    {"label": "sin(x)",      "function": "sin(x)",      "a": 0.0,  "b": 3.14159265, "x0": 1.0},
    {"label": "x³ - x",      "function": "x**3 - x",    "a": -2.0, "b": 2.0,        "x0": 1.0},
    {"label": "exp(-x²)",    "function": "exp(-x**2)",  "a": -3.0, "b": 3.0,        "x0": 0.5},
    {"label": "1/(1+x²)",    "function": "1/(1+x**2)",  "a": 0.0,  "b": 1.0,        "x0": 0.5},
    {"label": "x·cos(x)",    "function": "x*cos(x)",    "a": 0.0,  "b": 3.14159265, "x0": 1.0},
]


@app.get("/")
def root():
    return {"message": "NumIntegra API — MARIKO Lamine", "docs": "/docs"}


@app.get("/examples", response_model=list[ExampleItem])
def get_examples():
    return EXAMPLES


@app.post("/integrate", response_model=IntegrateResponse)
def integrate(req: IntegrateRequest):
    # Parsing SymPy
    try:
        expr = symbolic.parse(req.function)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    latex = symbolic.to_latex(expr)
    f = symbolic.to_numpy_func(expr)
    exact = symbolic.exact_integral(expr, req.a, req.b)

    # Calcul des méthodes sélectionnées
    raw = integ.run_all(f, req.a, req.b, req.n, req.methods, exact)

    # Données du graphique f(x)
    x_plot = np.linspace(req.a, req.b, 300)
    try:
        y_plot = f(x_plot).tolist()
    except Exception:
        y_plot = [float(f(xi)) for xi in x_plot]
    x_plot = x_plot.tolist()

    return IntegrateResponse(
        latex=latex,
        exact=exact,
        results=raw,
        plot_x=x_plot,
        plot_y=y_plot,
    )


@app.post("/derive", response_model=DerivationResponse)
def derive(req: DerivationRequest):
    # Parsing SymPy
    try:
        expr = symbolic.parse(req.function)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    latex = symbolic.to_latex(expr)
    f = symbolic.to_numpy_func(expr)

    # Valeur exacte de f'(x0)
    exact = symbolic.exact_derivative(expr, req.x0)

    # Calcul des méthodes sélectionnées
    raw = deriv.run_all(f, req.x0, req.h, req.methods, exact)

    # Courbe f(x) pour le graphique
    margin = abs(req.x0) * 0.5 + 1.0
    a_plot, b_plot = req.x0 - margin, req.x0 + margin
    x_plot = np.linspace(a_plot, b_plot, 300)
    try:
        y_plot = f(x_plot).tolist()
    except Exception:
        y_plot = [float(f(xi)) for xi in x_plot]

    # Courbe dérivée exacte
    dy_exact = None
    deriv_expr = symbolic.derivative_expr(expr)
    if deriv_expr is not None:
        df = symbolic.to_numpy_func(deriv_expr)
        try:
            dy_exact = df(x_plot).tolist()
        except Exception:
            dy_exact = [float(df(xi)) for xi in x_plot]

    return DerivationResponse(
        latex=latex,
        exact=exact,
        results=raw,
        plot_x=x_plot.tolist(),
        plot_y=y_plot,
        plot_dy_exact=dy_exact,
    )


@app.get("/convergence")
def convergence(function: str, a: float, b: float, method: str = "trapeze"):
    """Calcule l'erreur pour n = 2, 4, 8, ..., 1024 (courbe de convergence)."""
    try:
        expr = symbolic.parse(function)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    f = symbolic.to_numpy_func(expr)
    exact = symbolic.exact_integral(expr, a, b)
    if exact is None:
        raise HTTPException(status_code=400, detail="Valeur exacte non calculable pour cette fonction")

    ns = [2 ** k for k in range(1, 11)]   # 2, 4, 8, ..., 1024
    errors = []
    for n in ns:
        try:
            res = integ.METHODS.get(method, integ.trapeze)(f, a, b, n, exact)
            errors.append(res["error_abs"])
        except Exception:
            errors.append(None)

    return {"n_values": ns, "errors": errors, "method": method, "exact": exact}
