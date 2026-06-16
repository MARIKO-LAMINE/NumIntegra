import streamlit as st
import numpy as np
import plotly.graph_objects as go
import sys, os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "backend"))
import symbolic
import integration as integ
import derivation as deriv

# ── Configuration page ──────────────────────────────────────────────────────
st.set_page_config(
    page_title="NumIntegra",
    page_icon="∫",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── CSS personnalisé ─────────────────────────────────────────────────────────
st.markdown("""
<style>
  [data-testid="stSidebar"] { background: #0f2040; }
  [data-testid="stSidebar"] * { color: #e2e8f0 !important; }
  [data-testid="stSidebar"] .stSelectbox label,
  [data-testid="stSidebar"] .stTextInput label,
  [data-testid="stSidebar"] .stNumberInput label,
  [data-testid="stSidebar"] .stMultiSelect label { color: #93c5fd !important; font-size:13px; }
  [data-testid="stSidebar"] h1,
  [data-testid="stSidebar"] h2,
  [data-testid="stSidebar"] h3 { color: #ffffff !important; }
  .stButton > button {
    background: #1e64c8; color: white; font-weight: 700;
    border: none; border-radius: 10px; padding: 10px 0;
    width: 100%; font-size: 15px; letter-spacing: .5px;
    box-shadow: 0 4px 14px rgba(30,100,200,0.3);
  }
  .stButton > button:hover { background: #1a56b0; }
  .metric-best { background:#dcfce7; border:1.5px solid #22c55e;
                 border-radius:8px; padding:4px 10px;
                 color:#15803d; font-size:11px; font-weight:600; }
  .metric-exact { background:#dbeafe; border:1.5px solid #3b82f6;
                  border-radius:8px; padding:4px 10px;
                  color:#1d4ed8; font-size:11px; font-weight:600; }
</style>
""", unsafe_allow_html=True)

# ── SIDEBAR ──────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## ∫ NumIntegra")
    st.markdown("**MARIKO Lamine**  \nAnalyse Numérique · 2026")
    st.divider()

    mode = st.selectbox("Mode de calcul", ["Intégration numérique", "Dérivation numérique"])
    st.divider()

    fn_str = st.text_input("Fonction f(x)", value="sin(x)",
                           help="Syntaxe Python : sin(x), x**2, exp(-x**2), log(x)...")

    EXAMPLES = {
        "sin(x)": "sin(x)", "x³ - x": "x**3 - x",
        "exp(-x²)": "exp(-x**2)", "1/(1+x²)": "1/(1+x**2)", "x·cos(x)": "x*cos(x)",
    }
    ex = st.selectbox("Exemples", ["— choisir —"] + list(EXAMPLES.keys()))
    if ex != "— choisir —":
        fn_str = EXAMPLES[ex]

    st.divider()

    if "Intégration" in mode:
        st.markdown("**Paramètres**")
        col1, col2 = st.columns(2)
        with col1: a = st.number_input("Borne a", value=0.0, format="%.4f")
        with col2: b = st.number_input("Borne b", value=3.14159265, format="%.7f")
        n = st.slider("Subdivisions n", 2, 2000, 100, step=10)

        st.markdown("**Méthodes**")
        INT_OPTS = {
            "Rectangle gauche/droit": "rectangle_gauche",
            "Trapèzes":               "trapeze",
            "Simpson 1/3":            "simpson",
            "Simpson 3/8":            "simpson38",
            "Point milieu":           "milieu",
            "Gauss-Legendre":         "gauss",
        }
        selected_labels = st.multiselect("", list(INT_OPTS.keys()),
            default=["Trapèzes", "Simpson 1/3", "Gauss-Legendre"])
        selected_methods = [INT_OPTS[l] for l in selected_labels]

    else:
        st.markdown("**Paramètres**")
        x0 = st.number_input("Point x₀", value=1.0, format="%.4f")
        h  = st.number_input("Pas h", value=0.001, format="%.6f", min_value=1e-8)

        st.markdown("**Méthodes**")
        DER_OPTS = {
            "Forward — O(h)":    "forward",
            "Backward — O(h)":   "backward",
            "Central — O(h²)":   "central",
            "Dérivée seconde":    "order2",
        }
        selected_labels = st.multiselect("", list(DER_OPTS.keys()),
            default=["Forward — O(h)", "Central — O(h²)"])
        selected_methods = [DER_OPTS[l] for l in selected_labels]

    st.divider()
    calcul_btn = st.button("⚡  Calculer", use_container_width=True)

# ── PAGE PRINCIPALE ───────────────────────────────────────────────────────────
st.markdown("## NumIntegra — Outil d'Analyse Numérique")

if not calcul_btn:
    st.info("👈  Configurez les paramètres dans le panneau gauche, puis cliquez sur **Calculer**.")
    st.stop()

# ── Parsing de la fonction ────────────────────────────────────────────────────
try:
    expr = symbolic.parse(fn_str)
    f    = symbolic.to_numpy_func(expr)
    latex = symbolic.to_latex(expr)
except ValueError as e:
    st.error(f"❌ Fonction invalide : {e}")
    st.stop()

st.markdown(f"**Fonction :** &nbsp; $f(x) = {latex}$")
st.divider()

# ══════════════════════════════════════════════════════════════════════════════
#  MODE INTÉGRATION
# ══════════════════════════════════════════════════════════════════════════════
if "Intégration" in mode:

    if b <= a:
        st.error("❌ La borne b doit être strictement supérieure à a.")
        st.stop()
    if not selected_methods:
        st.warning("Sélectionnez au moins une méthode.")
        st.stop()

    exact = symbolic.exact_integral(expr, a, b)
    results = integ.run_all(f, a, b, n, selected_methods, exact)

    # ── Métriques ─────────────────────────────────────────────────────────────
    best_key = min(results, key=lambda k: results[k]["error_abs"])
    cols = st.columns(len(results) + (1 if exact is not None else 0))

    for i, (key, res) in enumerate(results.items()):
        label = key.replace("_", " ").title()
        badge = " ✅" if key == best_key else ""
        cols[i].metric(label + badge, f"{res['value']:.8f}",
                       f"err = {res['error_abs']:.2e}")

    if exact is not None:
        cols[-1].metric("EXACTE (SymPy)", f"{exact:.10f}", "référence")

    st.divider()

    # ── Tableau comparatif ────────────────────────────────────────────────────
    st.markdown("### Tableau comparatif")
    import pandas as pd
    rows = []
    for key, res in results.items():
        rows.append({
            "Méthode": key.replace("_", " ").title(),
            "Valeur numérique": f"{res['value']:.10f}",
            "Erreur absolue":   f"{res['error_abs']:.4e}",
            "Erreur relative":  f"{res['error_rel']:.6f} %" if res['error_rel'] else "—",
            "Temps (ms)":       res["time_ms"],
            "Meilleure":        "✅" if key == best_key else "",
        })
    if exact is not None:
        rows.append({
            "Méthode": "EXACTE (SymPy)",
            "Valeur numérique": f"{exact:.10f}",
            "Erreur absolue": "—", "Erreur relative": "—",
            "Temps (ms)": "—", "Meilleure": "📌",
        })
    st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)

    # ── Export CSV ────────────────────────────────────────────────────────────
    csv = pd.DataFrame(rows).to_csv(index=False)
    st.download_button("⬇ Télécharger CSV", csv, "resultats_numintegra.csv", "text/csv")

    st.divider()

    # ── Graphiques ────────────────────────────────────────────────────────────
    col_g1, col_g2 = st.columns(2)

    # Graphique 1 : Courbe f(x) + aire
    with col_g1:
        st.markdown("**Courbe de f(x) avec aire sous la courbe**")
        x_plot = np.linspace(a, b, 400)
        y_plot = f(x_plot)
        fig1 = go.Figure()
        fig1.add_trace(go.Scatter(
            x=x_plot, y=y_plot, mode="lines",
            line=dict(color="#1e64c8", width=2.5),
            fill="tozeroy", fillcolor="rgba(30,100,200,0.15)",
            name="f(x)"
        ))
        fig1.add_vline(x=a, line_dash="dot", line_color="#ef4444",
                       annotation_text=f"a={a}", annotation_position="top")
        fig1.add_vline(x=b, line_dash="dot", line_color="#ef4444",
                       annotation_text=f"b={b}", annotation_position="top")
        fig1.update_layout(height=300, margin=dict(t=20,b=30,l=40,r=10),
                           plot_bgcolor="#f8faff", paper_bgcolor="white",
                           xaxis=dict(gridcolor="#e2e8f0"),
                           yaxis=dict(gridcolor="#e2e8f0"))
        st.plotly_chart(fig1, use_container_width=True)

    # Graphique 2 : Convergence
    with col_g2:
        st.markdown("**Convergence — erreur vs n (log-log)**")
        if exact is not None and selected_methods:
            method_conv = selected_methods[0]
            ns = [2**k for k in range(1, 12)]
            errors = []
            for ni in ns:
                try:
                    r = integ.METHODS[method_conv](f, a, b, ni, exact)
                    errors.append(r["error_abs"] if r["error_abs"] > 0 else None)
                except Exception:
                    errors.append(None)

            fig2 = go.Figure()
            fig2.add_trace(go.Scatter(
                x=ns, y=errors, mode="lines+markers",
                line=dict(color="#7c3aed", width=2),
                marker=dict(size=7, color="#7c3aed"),
                name="Erreur"
            ))
            fig2.update_layout(
                height=300, margin=dict(t=20,b=30,l=40,r=10),
                xaxis=dict(type="log", title="n", gridcolor="#e2e8f0"),
                yaxis=dict(type="log", title="Erreur", gridcolor="#e2e8f0"),
                plot_bgcolor="#f8faff", paper_bgcolor="white"
            )
            st.plotly_chart(fig2, use_container_width=True)
        else:
            st.info("Valeur exacte nécessaire pour la courbe de convergence.")

# ══════════════════════════════════════════════════════════════════════════════
#  MODE DÉRIVATION
# ══════════════════════════════════════════════════════════════════════════════
else:

    if not selected_methods:
        st.warning("Sélectionnez au moins une méthode.")
        st.stop()

    exact = symbolic.exact_derivative(expr, x0)
    results = deriv.run_all(f, x0, h, selected_methods, exact)

    # ── Métriques ─────────────────────────────────────────────────────────────
    best_key = min(results, key=lambda k: results[k]["error_abs"])
    cols = st.columns(len(results) + (1 if exact is not None else 0))

    for i, (key, res) in enumerate(results.items()):
        badge = " ✅" if key == best_key else ""
        cols[i].metric(key.title() + badge, f"{res['value']:.8f}",
                       f"err = {res['error_abs']:.2e}")
    if exact is not None:
        cols[-1].metric("EXACTE (SymPy)", f"{exact:.8f}", "référence")

    st.divider()

    # ── Tableau comparatif ────────────────────────────────────────────────────
    st.markdown("### Tableau comparatif")
    import pandas as pd
    rows = []
    for key, res in results.items():
        rows.append({
            "Méthode":     key.title(),
            "f′(x₀)":     f"{res['value']:.10f}",
            "Erreur abs.": f"{res['error_abs']:.4e}",
            "Meilleure":   "✅" if key == best_key else "",
        })
    if exact is not None:
        rows.append({"Méthode": "EXACTE (SymPy)", "f′(x₀)": f"{exact:.10f}",
                     "Erreur abs.": "—", "Meilleure": "📌"})
    st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)

    import pandas as pd
    csv = pd.DataFrame(rows).to_csv(index=False)
    st.download_button("⬇ Télécharger CSV", csv, "resultats_derivation.csv", "text/csv")

    st.divider()

    # ── Graphique f(x) et f'(x) ───────────────────────────────────────────────
    col_g1, col_g2 = st.columns(2)

    margin = max(abs(x0) * 0.5, 1.5)
    x_plot = np.linspace(x0 - margin, x0 + margin, 400)
    y_plot = f(x_plot)

    deriv_expr = symbolic.derivative_expr(expr)
    df_exact = symbolic.to_numpy_func(deriv_expr) if deriv_expr else None

    with col_g1:
        st.markdown("**Courbe de f(x)**")
        fig3 = go.Figure()
        fig3.add_trace(go.Scatter(x=x_plot, y=y_plot, mode="lines",
            line=dict(color="#1e64c8", width=2.5), name="f(x)"))
        fig3.add_vline(x=x0, line_dash="dot", line_color="#ef4444",
                       annotation_text=f"x₀={x0}")
        fig3.update_layout(height=300, margin=dict(t=20,b=30,l=40,r=10),
                           plot_bgcolor="#f8faff", paper_bgcolor="white",
                           xaxis=dict(gridcolor="#e2e8f0"),
                           yaxis=dict(gridcolor="#e2e8f0"))
        st.plotly_chart(fig3, use_container_width=True)

    with col_g2:
        st.markdown("**Dérivée numérique vs exacte**")
        fig4 = go.Figure()
        if df_exact is not None:
            dy_exact = df_exact(x_plot)
            fig4.add_trace(go.Scatter(x=x_plot, y=dy_exact, mode="lines",
                line=dict(color="#e67e22", width=2, dash="dash"), name="f′(x) exacte"))
        # Dérivée centrale sur la courbe
        x_der = np.linspace(x0 - margin + h, x0 + margin - h, 200)
        dy_num = (f(x_der + h) - f(x_der - h)) / (2 * h)
        fig4.add_trace(go.Scatter(x=x_der, y=dy_num, mode="lines",
            line=dict(color="#1e64c8", width=2), name="f′(x) centrale"))
        fig4.add_vline(x=x0, line_dash="dot", line_color="#ef4444",
                       annotation_text=f"x₀={x0}")
        fig4.update_layout(height=300, margin=dict(t=20,b=30,l=40,r=10),
                           plot_bgcolor="#f8faff", paper_bgcolor="white",
                           xaxis=dict(gridcolor="#e2e8f0"),
                           yaxis=dict(gridcolor="#e2e8f0"))
        st.plotly_chart(fig4, use_container_width=True)
