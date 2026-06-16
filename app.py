import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "backend"))

from flask import Flask, request, jsonify, render_template
import numpy as np

import symbolic
import integration as integ
import derivation as deriv

app = Flask(__name__)


def _arr(val, ref):
    """Convert scalar or array to list, broadcasting scalar to match ref shape."""
    a = np.asarray(val, dtype=float)
    if a.ndim == 0:
        return np.full(len(ref), float(a)).tolist()
    return a.tolist()


def _clean(obj):
    """Replace NaN/Inf with None for JSON serialization."""
    if isinstance(obj, float):
        return None if (math.isnan(obj) or math.isinf(obj)) else obj
    if isinstance(obj, dict):
        return {k: _clean(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [_clean(v) for v in obj]
    return obj


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/examples")
def examples():
    return jsonify([
        {"label": "sin(x)", "fn": "sin(x)", "a": 0, "b": 3.14159265, "x0": 1.0},
        {"label": "x³ − x", "fn": "x**3 - x", "a": -1, "b": 2, "x0": 1.0},
        {"label": "exp(−x²)", "fn": "exp(-x**2)", "a": -2, "b": 2, "x0": 0.0},
        {"label": "1/(1+x²)", "fn": "1/(1+x**2)", "a": 0, "b": 1, "x0": 0.5},
        {"label": "x·cos(x)", "fn": "x*cos(x)", "a": 0, "b": 3.14159265, "x0": 1.0},
        {"label": "sqrt(1−x²)", "fn": "sqrt(1-x**2)", "a": 0, "b": 1, "x0": 0.5},
    ])


@app.route("/api/integrate", methods=["POST"])
def api_integrate():
    data = request.json
    try:
        fn_str = data.get("function", "sin(x)")
        a = float(data.get("a", 0))
        b = float(data.get("b", 3.14159265))
        n = int(data.get("n", 100))
        methods = data.get("methods", ["trapeze", "simpson", "gauss"])

        if b <= a:
            return jsonify({"error": "b doit être strictement supérieur à a"}), 400
        if n < 2 or n > 10000:
            return jsonify({"error": "n doit être entre 2 et 10000"}), 400

        expr = symbolic.parse(fn_str)
        f = symbolic.to_numpy_func(expr)
        latex = symbolic.to_latex(expr)

        exact_sym = symbolic.exact_integral(expr, a, b)
        exact_val = float(exact_sym) if exact_sym is not None else None

        results = integ.run_all(f, a, b, n, methods, exact_val)

        # Smooth curve for plotting
        x_arr = np.linspace(a, b, 600)
        y_arr = f(x_arr)

        # Visualization nodes (capped at 60 for clarity)
        viz_n = min(n, 60)
        h_vis = (b - a) / viz_n
        first_m = methods[0] if methods else "trapeze"

        if first_m == "rectangle_gauche":
            vx = np.linspace(a, a + h_vis * (viz_n - 1), viz_n)
            viz = {"type": "bar_left", "x": vx.tolist(), "y": _arr(f(vx), vx), "h": h_vis}
        elif first_m == "rectangle_droit":
            vx = np.linspace(a + h_vis, b, viz_n)
            viz = {"type": "bar_right", "x": vx.tolist(), "y": _arr(f(vx), vx), "h": h_vis}
        elif first_m == "milieu":
            vx = np.linspace(a + h_vis / 2, b - h_vis / 2, viz_n)
            viz = {"type": "bar_mid", "x": vx.tolist(), "y": _arr(f(vx), vx), "h": h_vis}
        else:
            vx = np.linspace(a, b, viz_n + 1)
            viz = {"type": "line", "x": vx.tolist(), "y": _arr(f(vx), vx)}

        return jsonify(_clean({
            "latex": latex,
            "exact": exact_val,
            "results": results,
            "curve": {"x": x_arr.tolist(), "y": _arr(y_arr, x_arr)},
            "viz": viz,
        }))
    except ValueError as e:
        return jsonify({"error": str(e)}), 400
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/api/derive", methods=["POST"])
def api_derive():
    data = request.json
    try:
        fn_str = data.get("function", "sin(x)")
        x0 = float(data.get("x0", 1.0))
        h = float(data.get("h", 0.001))
        methods = data.get("methods", ["forward", "central"])

        if h <= 0:
            return jsonify({"error": "h doit être strictement positif"}), 400

        expr = symbolic.parse(fn_str)
        f = symbolic.to_numpy_func(expr)
        latex = symbolic.to_latex(expr)

        exact_sym = symbolic.exact_derivative(expr, x0)
        exact_val = float(exact_sym) if exact_sym is not None else None

        results = deriv.run_all(f, x0, h, methods, exact_val)

        margin = max(abs(x0) * 0.5, 1.5)
        x_arr = np.linspace(x0 - margin, x0 + margin, 400)
        y_arr = f(x_arr)
        y0_val = float(f(x0))

        # Exact derivative curve
        d_expr = symbolic.derivative_expr(expr)
        df_fn = symbolic.to_numpy_func(d_expr) if d_expr else None
        dy_exact = _arr(df_fn(x_arr), x_arr) if df_fn is not None else None

        # Central numerical derivative curve
        x_der = np.linspace(x0 - margin + h, x0 + margin - h, 200)
        dy_num = _arr((f(x_der + h) - f(x_der - h)) / (2 * h), x_der)

        # Tangent line at x0
        slope = exact_val if exact_val is not None else float((f(x0 + h) - f(x0 - h)) / (2 * h))
        tang_x = [float(x0 - margin * 0.4), float(x0 + margin * 0.4)]
        tang_y = [y0_val + slope * (tang_x[0] - x0), y0_val + slope * (tang_x[1] - x0)]

        return jsonify(_clean({
            "latex": latex,
            "exact": exact_val,
            "results": results,
            "curve": {
                "x": x_arr.tolist(),
                "y": _arr(y_arr, x_arr),
                "dy_exact": dy_exact,
                "x_num": x_der.tolist(),
                "dy_num": dy_num,
            },
            "tangent": {"x": tang_x, "y": tang_y},
            "x0": x0,
            "y0": y0_val,
        }))
    except ValueError as e:
        return jsonify({"error": str(e)}), 400
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/api/convergence", methods=["POST"])
def api_convergence():
    data = request.json
    try:
        fn_str = data.get("function", "sin(x)")
        a = float(data.get("a", 0))
        b = float(data.get("b", 3.14159265))
        methods = data.get("methods", ["trapeze", "simpson", "gauss"])

        expr = symbolic.parse(fn_str)
        f = symbolic.to_numpy_func(expr)
        exact_sym = symbolic.exact_integral(expr, a, b)
        exact_val = float(exact_sym) if exact_sym is not None else None

        if exact_val is None:
            return jsonify({"error": "Valeur exacte indisponible pour la convergence"}), 400

        ns = [2**k for k in range(1, 12)]
        conv_data = {}
        for method in methods:
            if method in integ.METHODS:
                errors = []
                for ni in ns:
                    try:
                        r = integ.METHODS[method](f, a, b, ni, exact_val)
                        e = r["error_abs"]
                        errors.append(e if (e is not None and e > 1e-16) else None)
                    except Exception:
                        errors.append(None)
                conv_data[method] = errors

        return jsonify(_clean({"ns": ns, "data": conv_data}))
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True, port=5000)
