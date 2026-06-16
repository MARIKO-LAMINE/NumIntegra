from fpdf import FPDF


class CDC(FPDF):
    BLUE = (41, 128, 185)
    DARK = (44, 62, 80)
    LIGHT = (245, 248, 252)
    GRAY = (180, 180, 180)
    WHITE = (255, 255, 255)
    TEXT = (40, 40, 40)
    GREEN = (39, 174, 96)

    def header(self):
        self.set_fill_color(*self.BLUE)
        self.rect(0, 0, 210, 14, "F")
        self.set_font("Helvetica", "B", 9)
        self.set_text_color(*self.WHITE)
        self.set_xy(0, 3)
        self.cell(0, 8, "NumIntegra  |  Cahier des Charges  |  Analyse Numerique", align="C")
        self.set_text_color(*self.TEXT)
        self.set_y(18)

    def footer(self):
        self.set_y(-14)
        self.set_fill_color(*self.BLUE)
        self.rect(0, self.get_y(), 210, 14, "F")
        self.set_font("Helvetica", "I", 8)
        self.set_text_color(*self.WHITE)
        self.cell(0, 14, f"Page {self.page_no()}  |  NumIntegra - Outil d'Integration & Derivation Numerique", align="C")

    def cover(self):
        self.add_page()
        # Fond bleu total
        self.set_fill_color(*self.BLUE)
        self.rect(0, 0, 210, 297, "F")
        # Bande blanche centrale
        self.set_fill_color(*self.WHITE)
        self.rect(20, 90, 170, 110, "F")
        # Titre principal
        self.set_xy(20, 100)
        self.set_font("Helvetica", "B", 28)
        self.set_text_color(*self.BLUE)
        self.cell(170, 14, "NumIntegra", align="C", new_x="LMARGIN", new_y="NEXT")
        self.set_x(20)
        self.set_font("Helvetica", "", 13)
        self.set_text_color(*self.DARK)
        self.cell(170, 9, "Outil d'Integration & Derivation Numerique", align="C", new_x="LMARGIN", new_y="NEXT")
        # Separateur
        self.set_x(40)
        self.set_fill_color(*self.BLUE)
        self.rect(40, self.get_y() + 3, 130, 1.5, "F")
        self.ln(10)
        # Sous-titre
        self.set_x(20)
        self.set_font("Helvetica", "B", 11)
        self.set_text_color(*self.BLUE)
        self.cell(170, 8, "CAHIER DES CHARGES", align="C", new_x="LMARGIN", new_y="NEXT")
        self.set_x(20)
        self.set_font("Helvetica", "", 9)
        self.set_text_color(100, 100, 100)
        self.cell(170, 7, "Projet Academique  -  Analyse Numerique  -  2026", align="C", new_x="LMARGIN", new_y="NEXT")
        # Badges bas
        self.set_y(230)
        badges = ["SymPy", "SciPy", "NumPy", "FastAPI", "React.js"]
        x_start = 20
        for badge in badges:
            self.set_fill_color(*self.WHITE)
            self.set_text_color(*self.BLUE)
            self.set_font("Helvetica", "B", 9)
            self.set_x(x_start)
            self.cell(32, 8, badge, fill=True, align="C")
            x_start += 35
        self.ln(14)
        self.set_x(20)
        self.set_font("Helvetica", "", 9)
        self.set_text_color(200, 220, 255)
        self.cell(170, 6, "Stack : Python 3.11+ | FastAPI | React.js | Plotly.js | MathJax | TailwindCSS", align="C")

    def ch_title(self, num, title):
        self.ln(4)
        self.set_fill_color(*self.BLUE)
        self.set_text_color(*self.WHITE)
        self.set_font("Helvetica", "B", 11)
        self.cell(0, 9, f"  {num}.  {title}", fill=True, new_x="LMARGIN", new_y="NEXT")
        self.ln(3)
        self.set_text_color(*self.TEXT)

    def sec(self, title):
        self.ln(2)
        self.set_font("Helvetica", "B", 10)
        self.set_text_color(*self.BLUE)
        self.cell(0, 6, title, new_x="LMARGIN", new_y="NEXT")
        self.set_draw_color(*self.BLUE)
        self.set_line_width(0.4)
        self.line(self.l_margin, self.get_y(), self.w - self.r_margin, self.get_y())
        self.ln(3)
        self.set_text_color(*self.TEXT)

    def body(self, text):
        self.set_font("Helvetica", "", 9)
        self.set_text_color(*self.TEXT)
        self.multi_cell(0, 5, text)
        self.ln(2)

    def bullet(self, text, level=1, bold_part=None):
        self.set_font("Helvetica", "", 9)
        self.set_text_color(*self.TEXT)
        indent = (level - 1) * 5
        symbol = "-" if level == 1 else "*"
        self.set_x(self.l_margin + indent)
        self.cell(5, 5.5, symbol)
        self.set_x(self.l_margin + indent + 5)
        self.multi_cell(0, 5.5, text)

    def kv(self, key, val):
        self.set_fill_color(*self.LIGHT)
        self.set_font("Helvetica", "B", 9)
        self.set_text_color(*self.DARK)
        self.cell(52, 7, f"  {key}", fill=True, border="LTB")
        self.set_font("Helvetica", "", 9)
        self.set_text_color(*self.TEXT)
        self.cell(0, 7, f"  {val}", fill=True, border="RTB", new_x="LMARGIN", new_y="NEXT")

    def th(self, cols, widths):
        self.set_fill_color(*self.BLUE)
        self.set_text_color(*self.WHITE)
        self.set_font("Helvetica", "B", 9)
        for c, w in zip(cols, widths):
            self.cell(w, 7, f" {c}", fill=True, border=1)
        self.ln()
        self.set_text_color(*self.TEXT)

    def tr(self, cells, widths, alt=False):
        self.set_fill_color(245, 248, 252) if alt else self.set_fill_color(*self.WHITE)
        self.set_font("Helvetica", "", 8.5)
        self.set_text_color(*self.TEXT)
        for cell, w in zip(cells, widths):
            self.cell(w, 6.5, f" {cell}", fill=True, border=1)
        self.ln()

    def code(self, text):
        self.set_fill_color(28, 35, 46)
        self.set_text_color(200, 210, 230)
        self.set_font("Courier", "", 7.5)
        self.multi_cell(0, 4.8, text, fill=True)
        self.set_text_color(*self.TEXT)
        self.ln(3)

    def note_box(self, text):
        self.set_fill_color(235, 245, 255)
        self.set_draw_color(*self.BLUE)
        self.set_line_width(0.6)
        self.set_font("Helvetica", "I", 8.5)
        self.set_text_color(*self.DARK)
        y = self.get_y()
        self.multi_cell(0, 5.5, f"  Note : {text}", fill=True, border="L")
        self.set_draw_color(0, 0, 0)
        self.set_line_width(0.2)
        self.ln(2)


def build():
    pdf = CDC()
    pdf.set_auto_page_break(auto=True, margin=18)
    pdf.set_margins(15, 18, 15)

    # ── COUVERTURE ─────────────────────────────────────────────────────────
    pdf.cover()

    # ── PAGE 2 : Presentation + Objectifs ──────────────────────────────────
    pdf.add_page()

    pdf.ch_title("1", "PRESENTATION DU PROJET")
    pdf.body(
        "NumIntegra est une application web interactive destinee a l'etude et a la comparaison "
        "des methodes numeriques d'integration et de derivation. L'utilisateur saisit une "
        "expression mathematique et obtient immediatement les resultats de plusieurs methodes "
        "numeriques, compares a la solution analytique exacte calculee par SymPy. "
        "L'application est a la fois un outil de calcul et un support pedagogique visuel."
    )
    pdf.sec("Fiche d'identite")
    pairs = [
        ("Titre du projet", "NumIntegra - Calculateur d'Integration & Derivation Numerique"),
        ("Type", "Application Web d'Analyse Numerique"),
        ("Contexte", "Projet Academique - Cours d'Analyse Numerique (2026)"),
        ("Bibliotheques Python", "NumPy 1.26, SciPy 1.13, SymPy 1.12"),
        ("Backend", "Python 3.11+  /  FastAPI  /  Uvicorn"),
        ("Frontend", "React.js 18  /  Plotly.js  /  MathJax  /  TailwindCSS"),
        ("Communication", "REST API JSON (HTTP)"),
    ]
    for k, v in pairs:
        pdf.kv(k, v)

    pdf.ch_title("2", "OBJECTIFS DU PROJET")
    pdf.sec("Objectifs pedagogiques")
    items = [
        "Permettre a l'etudiant de comprendre visuellement le principe de l'integration numerique",
        "Illustrer la difference de precision et de convergence entre les methodes",
        "Montrer l'impact du pas h et du nombre de subdivisions n sur l'erreur",
        "Offrir une comparaison cote a cote : methodes numeriques vs solution exacte (SymPy)",
    ]
    for it in items:
        pdf.bullet(it)
    pdf.ln(2)
    pdf.sec("Objectifs techniques")
    items2 = [
        "Implementer au moins 6 methodes d'integration et 4 methodes de derivation",
        "Exposer une API REST avec FastAPI retournant des resultats JSON structures",
        "Afficher des graphiques interactifs (Plotly) : courbe, aire, convergence",
        "Afficher les formules mathematiques en LaTeX via MathJax",
        "Gerer les erreurs : fonction invalide, intervalle incorrect, divergence numerique",
    ]
    for it in items2:
        pdf.bullet(it)

    # ── PAGE 3 : Fonctionnalites ────────────────────────────────────────────
    pdf.add_page()
    pdf.ch_title("3", "FONCTIONNALITES DETAILLEES")

    pdf.sec("F1 - Saisie et validation de la fonction")
    pdf.body(
        "L'utilisateur saisit une expression mathematique dans un champ texte. "
        "La bibliotheque SymPy parse et valide l'expression automatiquement. "
        "La fonction validee est affichee en notation LaTeX dans l'interface grace a MathJax, "
        "offrant une verification visuelle immediate avant tout calcul."
    )
    for it in [
        "Syntaxe Python acceptee : x**2, sin(x), exp(-x), log(x), sqrt(x), cos(x)...",
        "Affichage LaTeX en temps reel de l'expression parsee",
        "Message d'erreur explicite si la syntaxe est incorrecte",
        "Boutons d'exemples precharges : sin(x), x**3 - x, exp(-x**2), 1/(1+x**2)",
    ]:
        pdf.bullet(it)
    pdf.ln(2)

    pdf.sec("F2 - Module Integration Numerique")
    pdf.body(
        "Ce module calcule l'integrale definie de f(x) sur l'intervalle [a, b] selon "
        "plusieurs methodes au choix. L'utilisateur selectionne les methodes a comparer, "
        "l'intervalle et le nombre de subdivisions n. Les resultats sont affiches dans "
        "un tableau comparatif avec la valeur exacte en reference."
    )
    pdf.th(["Methode", "Bibliotheque utilisee", "Ordre de convergence"], [65, 75, 50])
    rows = [
        ("Rectangle gauche / droit", "NumPy (implementation manuelle)", "O(h)"),
        ("Point milieu", "NumPy (implementation manuelle)", "O(h2)"),
        ("Methode des Trapezes", "NumPy + SciPy : trapezoid()", "O(h2)"),
        ("Regle de Simpson 1/3", "SciPy : simpson()", "O(h4)"),
        ("Regle de Simpson 3/8", "NumPy (implementation manuelle)", "O(h4)"),
        ("Quadrature de Gauss-Legendre", "NumPy : polynomial.legendre.leggauss()", "Tres eleve"),
        ("Valeur exacte (reference)", "SymPy : integrate()", "Analytique"),
    ]
    for i, r in enumerate(rows):
        pdf.tr(list(r), [65, 75, 50], alt=(i % 2 == 0))
    pdf.ln(3)

    pdf.sec("F3 - Module Derivation Numerique")
    pdf.body(
        "Ce module calcule la derivee numerique de f(x) en un point x0 en utilisant "
        "differentes formules de differences finies. L'utilisateur fournit le point x0 "
        "et le pas h. Les resultats sont compares a la derivee exacte calculee par SymPy."
    )
    pdf.th(["Methode", "Formule numerique", "Ordre"], [50, 105, 35])
    drows = [
        ("Forward (progressive)", "[f(x+h) - f(x)] / h", "O(h)"),
        ("Backward (retrograde)", "[f(x) - f(x-h)] / h", "O(h)"),
        ("Central (centree)", "[f(x+h) - f(x-h)] / (2h)", "O(h2)"),
        ("Derivee seconde", "[f(x+h) - 2f(x) + f(x-h)] / h2", "O(h2)"),
        ("Derivee exacte (reference)", "SymPy : diff()", "Analytique"),
    ]
    for i, r in enumerate(drows):
        pdf.tr(list(r), [50, 105, 35], alt=(i % 2 == 0))
    pdf.ln(3)

    pdf.sec("F4 - Parametres de configuration")
    for it in [
        "Intervalle [a, b] : bornes de l'integration (ex: a=0, b=3.14159)",
        "Nombre de subdivisions n : de 2 a 10 000 (impacte la precision et le temps)",
        "Pas h : calcule automatiquement  h = (b - a) / n",
        "Point x0 : pour la derivation numerique (ex: x0 = 2.0)",
        "Pas h manuel pour la derivation : valeur par defaut 0.001",
        "Selection multiple : l'utilisateur coche les methodes qu'il souhaite comparer",
    ]:
        pdf.bullet(it)

    # ── PAGE 4 : Resultats + Visualisations ────────────────────────────────
    pdf.add_page()
    pdf.ch_title("3", "FONCTIONNALITES DETAILLEES (suite)")

    pdf.sec("F5 - Resultats et tableau comparatif")
    pdf.body(
        "Les resultats de toutes les methodes selectionnees sont affiches dans un tableau "
        "comparatif clair. La meilleure methode (erreur minimale) est mise en evidence "
        "par une couleur verte. La valeur exacte SymPy sert de reference absolue."
    )
    pdf.th(["Methode", "Valeur numerique", "Erreur absolue", "Erreur relative", "Temps (ms)"],
           [50, 35, 35, 35, 25])
    ex = [
        ("Rectangle gauche", "1.9835420", "0.016458", "0.823 %", "0.3"),
        ("Trapezes (n=100)", "1.9998355", "0.000165", "0.008 %", "0.8"),
        ("Simpson 1/3", "1.9999997", "0.0000003", "0.00001 %", "0.5"),
        ("Gauss-Legendre", "2.0000000", "1.2e-14", "6.1e-15 %", "0.3"),
        ("EXACTE (SymPy)", "2.0000000", "---", "---", "---"),
    ]
    for i, r in enumerate(ex):
        pdf.tr(list(r), [50, 35, 35, 35, 25], alt=(i % 2 == 0))
    pdf.note_box("La ligne 'EXACTE (SymPy)' est calculee analytiquement et sert de reference pour toutes les erreurs.")
    pdf.ln(1)

    pdf.sec("F6 - Visualisations graphiques")
    for it in [
        "Graphique 1 : Courbe de f(x) sur [a,b] avec l'aire sous la courbe coloree",
        "Graphique 2 : Visualisation des rectangles OU trapezes selon la methode selectionnee",
        "Graphique 3 : Courbe de convergence - erreur en fonction de n (echelle logarithmique)",
        "Graphique 4 : Courbe de la derivee numerique vs derivee exacte (superposition)",
        "Tous les graphiques sont interactifs : zoom, survol (tooltip), export en PNG",
    ]:
        pdf.bullet(it)

    # ── PAGE 5 : Architecture ──────────────────────────────────────────────
    pdf.add_page()
    pdf.ch_title("4", "ARCHITECTURE TECHNIQUE")

    pdf.sec("Schema d'architecture generale")
    pdf.code(
        "  NAVIGATEUR (Client)\n"
        "  +----------------------------------------------+\n"
        "  |  React.js  +  Plotly.js  +  MathJax          |\n"
        "  |  - Formulaire saisie de la fonction          |\n"
        "  |  - Selection des methodes a comparer         |\n"
        "  |  - Tableau comparatif des resultats          |\n"
        "  |  - Graphiques interactifs (Plotly)           |\n"
        "  +------------------+---------------------------+\n"
        "                     |  HTTP REST  (JSON)\n"
        "                     v\n"
        "  SERVEUR (Python)\n"
        "  +----------------------------------------------+\n"
        "  |  FastAPI  (Uvicorn)                          |\n"
        "  |                                              |\n"
        "  |  +----------+ +-----------+ +------------+  |\n"
        "  |  |  SymPy   | |   SciPy   | |   NumPy    |  |\n"
        "  |  | Parsing  | | trapezoid | | linspace   |  |\n"
        "  |  | integrate| | simpson   | | leggauss   |  |\n"
        "  |  | diff     | | quad      | | diff       |  |\n"
        "  |  | latex()  | |           | | meshgrid   |  |\n"
        "  |  +----------+ +-----------+ +------------+  |\n"
        "  +----------------------------------------------+"
    )

    pdf.sec("Structure des fichiers du projet")
    pdf.code(
        "numintegra/\n"
        "+-- backend/\n"
        "|   +-- main.py            <- FastAPI : routes, CORS, demarrage serveur\n"
        "|   +-- integration.py     <- Toutes les methodes d'integration numerique\n"
        "|   +-- derivation.py      <- Toutes les methodes de derivation numerique\n"
        "|   +-- symbolic.py        <- SymPy : parsing, valeurs exactes, rendu LaTeX\n"
        "|   +-- schemas.py         <- Modeles Pydantic (validation des donnees entrees)\n"
        "|   +-- requirements.txt   <- Dependances Python\n"
        "|\n"
        "+-- frontend/\n"
        "|   +-- src/\n"
        "|       +-- App.jsx\n"
        "|       +-- components/\n"
        "|       |   +-- FunctionInput.jsx     <- Champ de saisie + rendu LaTeX\n"
        "|       |   +-- ModuleSelector.jsx    <- Choix : Integration / Derivation\n"
        "|       |   +-- ParameterForm.jsx     <- Saisie [a,b], n, h, x0\n"
        "|       |   +-- MethodSelector.jsx    <- Cases a cocher des methodes\n"
        "|       |   +-- ResultsTable.jsx      <- Tableau comparatif des resultats\n"
        "|       |   +-- FunctionPlot.jsx      <- Courbe f(x) + aire coloree\n"
        "|       |   +-- ConvergencePlot.jsx   <- Courbe erreur vs n\n"
        "|       |   +-- DerivativePlot.jsx    <- Numerique vs exacte\n"
        "|       +-- services/\n"
        "|           +-- api.js                <- Appels HTTP vers le backend\n"
        "|\n"
        "+-- README.md"
    )

    # ── PAGE 6 : API ───────────────────────────────────────────────────────
    pdf.add_page()
    pdf.ch_title("5", "SPECIFICATION DE L'API REST")

    pdf.sec("POST /integrate  -  Calcul d'integration numerique")
    pdf.set_font("Helvetica", "B", 9)
    pdf.cell(0, 5, "Corps de la requete (JSON) :", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(1)
    pdf.code(
        '{\n'
        '  "function" : "sin(x)",\n'
        '  "a"        : 0,\n'
        '  "b"        : 3.14159265,\n'
        '  "n"        : 100,\n'
        '  "methods"  : ["rectangle_gauche", "trapeze", "simpson", "gauss"]\n'
        '}'
    )
    pdf.set_font("Helvetica", "B", 9)
    pdf.cell(0, 5, "Reponse JSON :", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(1)
    pdf.code(
        '{\n'
        '  "latex"  : "\\\\sin(x)",\n'
        '  "exact"  : 2.0,\n'
        '  "results": {\n'
        '    "rectangle_gauche": { "value": 1.9835420, "error_abs": 0.01646, "error_rel": 0.823,  "time_ms": 0.3 },\n'
        '    "trapeze"         : { "value": 1.9998355, "error_abs": 0.00016, "error_rel": 0.008,  "time_ms": 0.8 },\n'
        '    "simpson"         : { "value": 1.9999997, "error_abs": 3.0e-7,  "error_rel": 1.5e-5, "time_ms": 0.5 },\n'
        '    "gauss"           : { "value": 2.0000000, "error_abs": 1.2e-14, "error_rel": 6.1e-15,"time_ms": 0.3 }\n'
        '  },\n'
        '  "plot_data": { "x": [0.0, 0.031, 0.063, "..."], "y": [0.0, 0.031, 0.063, "..."] }\n'
        '}'
    )

    pdf.sec("POST /derive  -  Calcul de derivation numerique")
    pdf.set_font("Helvetica", "B", 9)
    pdf.cell(0, 5, "Corps de la requete (JSON) :", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(1)
    pdf.code(
        '{\n'
        '  "function" : "x**3 + 2*x",\n'
        '  "x0"       : 2.0,\n'
        '  "h"        : 0.001,\n'
        '  "methods"  : ["forward", "backward", "central", "order2"]\n'
        '}'
    )
    pdf.set_font("Helvetica", "B", 9)
    pdf.cell(0, 5, "Reponse JSON :", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(1)
    pdf.code(
        '{\n'
        '  "latex"   : "x^{3} + 2x",\n'
        '  "exact"   : 14.0,\n'
        '  "results" : {\n'
        '    "forward"  : { "value": 14.006001, "error_abs": 0.006001 },\n'
        '    "backward" : { "value": 13.994001, "error_abs": 0.005999 },\n'
        '    "central"  : { "value": 14.000001, "error_abs": 1.0e-6   },\n'
        '    "order2"   : { "value": 14.000000, "error_abs": 2.0e-8   }\n'
        '  }\n'
        '}'
    )
    pdf.note_box(
        "La derivee de x**3 + 2x en x=2 est : 3*(2)**2 + 2 = 14.0 "
        "La methode centrale est la plus precise grace a son ordre O(h2)."
    )

    # ── PAGE 7 : Planning + Validation ─────────────────────────────────────
    pdf.add_page()
    pdf.ch_title("6", "PLANNING DE REALISATION  (7 jours)")

    pdf.th(["Phase", "Taches detaillees", "Duree"], [22, 140, 28])
    planning = [
        ("Phase 1", "Installation Python, Node.js, creation structure dossiers, git init", "Jour 1"),
        ("Phase 2", "Backend : implementation des 6 methodes d'integration + tests unitaires", "Jours 2-3"),
        ("Phase 3", "Backend : methodes de derivation + integration SymPy + routes FastAPI", "Jour 4"),
        ("Phase 4", "Frontend : formulaire, cases a cocher, tableau comparatif React.js", "Jour 5"),
        ("Phase 5", "Frontend : graphiques Plotly.js (courbe, aire, convergence, derivee)", "Jour 6"),
        ("Phase 6", "Integration frontend/backend, tests complets, corrections, README", "Jour 7"),
    ]
    for i, r in enumerate(planning):
        pdf.tr(list(r), [22, 140, 28], alt=(i % 2 == 0))
    pdf.ln(5)

    pdf.ch_title("7", "CRITERES DE VALIDATION")

    pdf.sec("Criteres fonctionnels")
    for it in [
        "La fonction est correctement parsee et affichee en LaTeX via SymPy",
        "Toutes les 6 methodes d'integration produisent des resultats corrects",
        "Toutes les 4 methodes de derivation produisent des resultats corrects",
        "La valeur exacte SymPy est calculee et affichee comme reference",
        "Le tableau comparatif affiche : valeur, erreur absolue, erreur relative, temps ms",
        "La methode la plus precise est mise en evidence (surlignage vert)",
        "L'erreur absolue et relative sont bien calculees par rapport a la valeur exacte",
    ]:
        pdf.bullet(it)
    pdf.ln(2)

    pdf.sec("Criteres visuels")
    for it in [
        "La courbe f(x) avec l'aire sous la courbe est correctement tracee",
        "La visualisation des rectangles ou trapezes correspond a la methode choisie",
        "La courbe de convergence (erreur vs n) est bien decroissante en echelle log",
        "La courbe de derivee numerique est superposee a la derivee exacte",
        "Tous les graphiques sont interactifs (zoom, tooltip, export PNG)",
    ]:
        pdf.bullet(it)
    pdf.ln(2)

    pdf.sec("Criteres de qualite")
    for it in [
        "Temps de reponse de l'API < 2 secondes pour n <= 1000",
        "L'application gere les fonctions invalides avec un message d'erreur clair",
        "L'application gere les intervalles incorrects (a >= b)",
        "Interface responsive : fonctionne sur desktop et tablette",
        "Le code backend est organise en modules distincts (integration, derivation, symbolic)",
    ]:
        pdf.bullet(it)

    # ── PAGE 8 : Technologies + Dependances ────────────────────────────────
    pdf.add_page()
    pdf.ch_title("8", "TECHNOLOGIES ET DEPENDANCES")

    pdf.sec("Tableau des technologies")
    pdf.th(["Couche", "Technologie", "Version", "Role dans le projet"], [30, 40, 22, 98])
    tech = [
        ("Backend", "Python", "3.11+", "Langage principal du serveur"),
        ("Backend", "FastAPI", "0.111", "Framework web API REST"),
        ("Backend", "Uvicorn", "0.30", "Serveur ASGI pour FastAPI"),
        ("Numerique", "NumPy", "1.26", "Calculs numeriques, tableaux, FFT"),
        ("Numerique", "SciPy", "1.13", "simpson(), trapezoid(), quad()"),
        ("Symbolique", "SymPy", "1.12", "Parsing, derivation, integration exacte, LaTeX"),
        ("Validation", "Pydantic", "2.7", "Validation des donnees entrees dans l'API"),
        ("Frontend", "React.js", "18.2", "Interface utilisateur dynamique"),
        ("Graphiques", "Plotly.js", "2.27", "Graphiques interactifs dans le navigateur"),
        ("Maths rendu", "MathJax", "3.x", "Affichage LaTeX dans le navigateur"),
        ("Style", "TailwindCSS", "3.4", "Design et mise en page de l'interface"),
    ]
    for i, r in enumerate(tech):
        pdf.tr(list(r), [30, 40, 22, 98], alt=(i % 2 == 0))
    pdf.ln(4)

    pdf.sec("Fichier requirements.txt (Backend Python)")
    pdf.code(
        "fastapi==0.111.0\n"
        "uvicorn==0.30.0\n"
        "sympy==1.12\n"
        "scipy==1.13.0\n"
        "numpy==1.26.4\n"
        "pydantic==2.7.0"
    )

    pdf.sec("Fichier package.json (Frontend Node.js)")
    pdf.code(
        '{\n'
        '  "dependencies": {\n'
        '    "react"       : "^18.2.0",\n'
        '    "react-dom"   : "^18.2.0",\n'
        '    "plotly.js"   : "^2.27.0",\n'
        '    "react-plotly.js": "^2.6.0",\n'
        '    "axios"       : "^1.6.0",\n'
        '    "tailwindcss" : "^3.4.0"\n'
        '  }\n'
        '}'
    )

    pdf.sec("Commandes de demarrage")
    pdf.code(
        "# Demarrer le backend\n"
        "cd backend\n"
        "pip install -r requirements.txt\n"
        "uvicorn main:app --reload --port 8000\n"
        "\n"
        "# Demarrer le frontend (autre terminal)\n"
        "cd frontend\n"
        "npm install\n"
        "npm start\n"
        "\n"
        "# Acces a l'application\n"
        "Frontend  : http://localhost:3000\n"
        "API docs  : http://localhost:8000/docs  (Swagger UI automatique)"
    )

    out = r"c:\Users\HP\OneDrive\Bureau\MARIKO\PROJET_PERSO\Cahier_des_Charges_NumIntegra.pdf"
    pdf.output(out)
    print(f"PDF genere avec succes : {out}")


if __name__ == "__main__":
    build()
