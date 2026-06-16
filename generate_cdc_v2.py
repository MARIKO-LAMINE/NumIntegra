from fpdf import FPDF


# ─────────────────────────────────────────────
#  PALETTE & BASE CLASS
# ─────────────────────────────────────────────
class CDC(FPDF):
    BLUE   = (30, 100, 200)
    NAVY   = (20, 40, 80)
    LIGHT  = (240, 245, 255)
    WHITE  = (255, 255, 255)
    TEXT   = (30, 30, 30)
    GRAY   = (120, 120, 120)
    GREEN  = (34, 153, 84)
    ORANGE = (211, 84, 0)
    RED    = (192, 57, 43)

    def header(self):
        self.set_fill_color(*self.NAVY)
        self.rect(0, 0, 210, 13, "F")
        self.set_fill_color(*self.BLUE)
        self.rect(0, 13, 210, 2, "F")
        self.set_font("Helvetica", "B", 8.5)
        self.set_text_color(*self.WHITE)
        self.set_xy(0, 2)
        self.cell(0, 9, "NumIntegra  |  Cahier des Charges  |  MARIKO Lamine  |  2026", align="C")
        self.set_text_color(*self.TEXT)
        self.set_y(20)

    def footer(self):
        self.set_y(-13)
        self.set_fill_color(*self.NAVY)
        self.rect(0, self.get_y(), 210, 13, "F")
        self.set_font("Helvetica", "I", 7.5)
        self.set_text_color(*self.WHITE)
        self.cell(0, 13, f"Page {self.page_no()}  |  NumIntegra - Outil d'Integration & Derivation  |  Analyse Numerique 2026", align="C")

    # ── Titres ────────────────────────────────
    def ch(self, num, title):
        self.ln(3)
        self.set_fill_color(*self.NAVY)
        self.set_text_color(*self.WHITE)
        self.set_font("Helvetica", "B", 11)
        self.cell(0, 9, f"   {num}.  {title.upper()}", fill=True, new_x="LMARGIN", new_y="NEXT")
        self.ln(3)
        self.set_text_color(*self.TEXT)

    def sec(self, title):
        self.ln(2)
        self.set_font("Helvetica", "B", 9.5)
        self.set_text_color(*self.BLUE)
        self.cell(0, 6, f"  {title}", new_x="LMARGIN", new_y="NEXT")
        self.set_draw_color(*self.BLUE)
        self.set_line_width(0.5)
        self.line(self.l_margin, self.get_y(), self.w - self.r_margin, self.get_y())
        self.ln(3)
        self.set_text_color(*self.TEXT)
        self.set_draw_color(0, 0, 0)
        self.set_line_width(0.2)

    def subsec(self, title):
        self.ln(1)
        self.set_font("Helvetica", "B", 9)
        self.set_text_color(*self.NAVY)
        self.cell(0, 6, f"    > {title}", new_x="LMARGIN", new_y="NEXT")
        self.set_text_color(*self.TEXT)

    # ── Texte & listes ────────────────────────
    def body(self, text):
        self.set_font("Helvetica", "", 9)
        self.set_text_color(*self.TEXT)
        self.multi_cell(0, 5.2, text)
        self.ln(1.5)

    def bullet(self, text, level=1):
        self.set_font("Helvetica", "", 9)
        self.set_text_color(*self.TEXT)
        indent = (level - 1) * 6
        sym = "-" if level == 1 else "o"
        self.set_x(self.l_margin + indent)
        self.cell(5, 5.5, sym)
        self.set_x(self.l_margin + indent + 5)
        self.multi_cell(0, 5.5, text)

    def formula(self, label, expr):
        self.set_font("Helvetica", "B", 8.5)
        self.set_fill_color(245, 248, 255)
        self.set_text_color(*self.NAVY)
        self.cell(42, 7, f"  {label} :", fill=True, border="LTB")
        self.set_font("Courier", "", 9)
        self.set_text_color(*self.BLUE)
        self.cell(0, 7, f"  {expr}", fill=True, border="RTB", new_x="LMARGIN", new_y="NEXT")
        self.set_text_color(*self.TEXT)

    # ── Tableaux ──────────────────────────────
    def kv(self, k, v):
        self.set_fill_color(*self.LIGHT)
        self.set_font("Helvetica", "B", 9)
        self.set_text_color(*self.NAVY)
        self.cell(52, 7, f"  {k}", fill=True, border="LTB")
        self.set_font("Helvetica", "", 9)
        self.set_text_color(*self.TEXT)
        self.cell(0, 7, f"  {v}", fill=True, border="RTB", new_x="LMARGIN", new_y="NEXT")

    def th(self, cols, widths):
        self.set_fill_color(*self.NAVY)
        self.set_text_color(*self.WHITE)
        self.set_font("Helvetica", "B", 8.5)
        for c, w in zip(cols, widths):
            self.cell(w, 7, f" {c}", fill=True, border=1, align="C")
        self.ln()
        self.set_text_color(*self.TEXT)

    def tr(self, cells, widths, alt=False, bold_last=False):
        self.set_fill_color(240, 245, 255) if alt else self.set_fill_color(*self.WHITE)
        for i, (cell, w) in enumerate(zip(cells, widths)):
            font = "B" if (bold_last and i == len(cells)-1) else ""
            self.set_font("Helvetica", font, 8.5)
            self.set_text_color(*self.TEXT)
            self.cell(w, 6.5, f" {cell}", fill=True, border=1)
        self.ln()

    # ── Code & boites ─────────────────────────
    def code(self, text):
        self.set_fill_color(22, 30, 46)
        self.set_text_color(190, 210, 240)
        self.set_font("Courier", "", 7.5)
        self.multi_cell(0, 4.8, text, fill=True)
        self.set_text_color(*self.TEXT)
        self.ln(2)

    def info_box(self, text, color=None):
        c = color or self.BLUE
        self.set_fill_color(c[0], c[1], c[2], )
        self.set_draw_color(*c)
        self.set_line_width(0.8)
        self.set_font("Helvetica", "I", 8.5)
        self.set_text_color(*self.NAVY)
        self.set_fill_color(235, 243, 255)
        self.multi_cell(0, 5.5, f"  {text}", fill=True, border="L")
        self.set_line_width(0.2)
        self.set_draw_color(0, 0, 0)
        self.ln(2)

    def risk_row(self, risque, impact, proba, mitigation, alt=False):
        self.set_fill_color(240, 245, 255) if alt else self.set_fill_color(*self.WHITE)
        self.set_font("Helvetica", "", 8)
        self.set_text_color(*self.TEXT)
        self.cell(45, 6.5, f" {risque}", fill=True, border=1)
        # Impact en couleur
        col = self.RED if impact == "Haut" else (self.ORANGE if impact == "Moyen" else self.GREEN)
        self.set_text_color(*col)
        self.set_font("Helvetica", "B", 8)
        self.cell(20, 6.5, f" {impact}", fill=True, border=1, align="C")
        self.set_text_color(*self.TEXT)
        self.set_font("Helvetica", "", 8)
        self.cell(20, 6.5, f" {proba}", fill=True, border=1, align="C")
        self.cell(0, 6.5, f" {mitigation}", fill=True, border=1)
        self.ln()
        self.set_text_color(*self.TEXT)


# ─────────────────────────────────────────────
#  CONSTRUCTION DU PDF
# ─────────────────────────────────────────────
def build():
    pdf = CDC()
    pdf.set_auto_page_break(auto=True, margin=18)
    pdf.set_margins(15, 20, 15)

    # ══════════════════════════════════════════
    #  PAGE DE COUVERTURE
    # ══════════════════════════════════════════
    pdf.add_page()
    # Fond dégradé simulé
    pdf.set_fill_color(*pdf.NAVY)
    pdf.rect(0, 0, 210, 297, "F")
    pdf.set_fill_color(*pdf.BLUE)
    pdf.rect(0, 0, 210, 160, "F")

    # Bande blanche centrale
    pdf.set_fill_color(*pdf.WHITE)
    pdf.rect(18, 95, 174, 120, "F")

    # Logo textuel
    pdf.set_xy(18, 100)
    pdf.set_font("Helvetica", "B", 32)
    pdf.set_text_color(*pdf.NAVY)
    pdf.cell(174, 16, "NumIntegra", align="C", new_x="LMARGIN", new_y="NEXT")

    pdf.set_x(18)
    pdf.set_font("Helvetica", "", 12)
    pdf.set_text_color(*pdf.BLUE)
    pdf.cell(174, 8, "Outil d'Integration & Derivation Numerique", align="C", new_x="LMARGIN", new_y="NEXT")

    # Ligne séparatrice
    pdf.set_fill_color(*pdf.BLUE)
    pdf.rect(38, pdf.get_y() + 4, 134, 1.5, "F")
    pdf.ln(12)

    # Titre du document
    pdf.set_x(18)
    pdf.set_font("Helvetica", "B", 13)
    pdf.set_text_color(*pdf.NAVY)
    pdf.cell(174, 9, "CAHIER DES CHARGES  -  VERSION COMPLETE", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(3)

    # Informations auteur
    pdf.set_x(18)
    pdf.set_font("Helvetica", "B", 10)
    pdf.set_text_color(*pdf.BLUE)
    pdf.cell(174, 7, "Etudiant : MARIKO Lamine", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.set_x(18)
    pdf.set_font("Helvetica", "", 9)
    pdf.set_text_color(100, 100, 130)
    pdf.cell(174, 6, "Projet Academique  |  Cours d'Analyse Numerique  |  Annee 2026", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(8)

    # Badges bibliothèques
    badges = [("SymPy", pdf.BLUE), ("SciPy", pdf.NAVY), ("NumPy", (39, 120, 60)),
              ("FastAPI", (155, 89, 182)), ("React.js", (41, 182, 246))]
    x0 = 26
    pdf.set_y(pdf.get_y() + 2)
    for name, col in badges:
        pdf.set_fill_color(*col)
        pdf.set_text_color(*pdf.WHITE)
        pdf.set_font("Helvetica", "B", 8)
        pdf.set_x(x0)
        pdf.cell(30, 8, name, fill=True, align="C")
        x0 += 33

    # Bas de page couverture
    pdf.set_y(260)
    pdf.set_x(18)
    pdf.set_font("Helvetica", "", 8)
    pdf.set_text_color(180, 200, 255)
    pdf.cell(174, 6, "Stack : Python 3.11  |  FastAPI  |  React.js 18  |  Plotly.js  |  MathJax  |  TailwindCSS", align="C")

    # ══════════════════════════════════════════
    #  TABLE DES MATIERES
    # ══════════════════════════════════════════
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 14)
    pdf.set_text_color(*pdf.NAVY)
    pdf.cell(0, 10, "TABLE DES MATIERES", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.set_fill_color(*pdf.BLUE)
    pdf.rect(15, pdf.get_y(), 180, 1.5, "F")
    pdf.ln(6)

    toc = [
        ("1.", "Présentation du Projet",                    "3"),
        ("2.", "Contexte et Justification",                 "3"),
        ("3.", "Objectifs du Projet",                       "3"),
        ("4.", "Acteurs et Cas d'Utilisation",              "4"),
        ("5.", "Fonctionnalités Détaillées",                "5"),
        ("6.", "Formules Mathématiques des Méthodes",       "6"),
        ("7.", "Maquettes de l'Interface (Wireframes)",     "7"),
        ("8.", "Architecture Technique",                    "8"),
        ("9.", "Spécification de l'API REST",               "9"),
        ("10.", "Contraintes Non-Fonctionnelles",           "10"),
        ("11.", "Gestion des Risques",                      "10"),
        ("12.", "Planning de Réalisation",                  "11"),
        ("13.", "Critères de Validation",                   "11"),
        ("14.", "Technologies et Dépendances",              "12"),
        ("15.", "Glossaire",                                "12"),
    ]
    for num, title, page in toc:
        pdf.set_font("Helvetica", "B", 9)
        pdf.set_text_color(*pdf.NAVY)
        pdf.cell(12, 7, num)
        pdf.set_font("Helvetica", "", 9)
        pdf.set_text_color(*pdf.TEXT)
        # Ligne de points
        w_title = pdf.get_string_width(title)
        pdf.cell(w_title + 2, 7, title)
        dots_w = 165 - 12 - w_title - 2 - 10
        pdf.set_font("Helvetica", "", 9)
        pdf.set_text_color(*pdf.GRAY)
        pdf.cell(dots_w, 7, "." * int(dots_w / 1.8), align="L")
        pdf.set_font("Helvetica", "B", 9)
        pdf.set_text_color(*pdf.BLUE)
        pdf.cell(10, 7, page, align="R", new_x="LMARGIN", new_y="NEXT")

    # ══════════════════════════════════════════
    #  PAGE 3 : Présentation + Contexte + Objectifs
    # ══════════════════════════════════════════
    pdf.add_page()

    pdf.ch("1", "Presentation du Projet")
    pdf.kv("Titre", "NumIntegra - Outil d'Integration & Derivation Numerique")
    pdf.kv("Auteur", "MARIKO Lamine")
    pdf.kv("Contexte", "Projet Academique - Cours d'Analyse Numerique (2026)")
    pdf.kv("Bibliotheques", "NumPy 1.26  |  SciPy 1.13  |  SymPy 1.12")
    pdf.kv("Backend", "Python 3.11+  /  FastAPI 0.111  /  Uvicorn 0.30")
    pdf.kv("Frontend", "React.js 18  /  Plotly.js 2.27  /  MathJax 3  /  TailwindCSS 3.4")
    pdf.kv("Communication", "API REST JSON (HTTP/HTTPS)")
    pdf.ln(2)

    pdf.ch("2", "Contexte et Justification")
    pdf.body(
        "L'analyse numerique est une discipline fondamentale en mathematiques appliquees et en "
        "informatique scientifique. Elle permet de resoudre des problemes continus (integrales, "
        "derivees, equations differentielles) par des approximations discretes calculables par "
        "ordinateur. Les etudiants doivent maitriser plusieurs methodes et comprendre leurs "
        "differences en termes de precision, de convergence et de complexite algorithmique.\n\n"
        "NumIntegra repond a ce besoin en offrant un outil web interactif qui permet de saisir "
        "une fonction, de choisir une methode numerique, et d'observer immediatement les "
        "resultats avec leur comparaison a la solution exacte. L'objectif est double : "
        "calculer efficacement et comprendre visuellement."
    )
    pdf.info_box(
        "NumIntegra n'est pas un simple calculateur : c'est un outil pedagogique qui rend "
        "visible l'erreur numerique, la convergence et l'impact des parametres (n, h) "
        "sur la precision des resultats."
    )

    pdf.ch("3", "Objectifs du Projet")
    pdf.sec("Objectifs pedagogiques")
    for it in [
        "Permettre a l'etudiant de visualiser le principe de l'integration numerique (aires)",
        "Illustrer la difference de precision entre les methodes (rectangles < trapezes < Simpson < Gauss)",
        "Montrer l'impact du pas h et du nombre de subdivisions n sur l'erreur numerique",
        "Fournir une comparaison directe : valeur numerique vs solution exacte analytique (SymPy)",
        "Rendre comprehensible la notion de convergence via une courbe erreur = f(n)",
    ]:
        pdf.bullet(it)
    pdf.ln(2)
    pdf.sec("Objectifs techniques")
    for it in [
        "Implementer 6 methodes d'integration et 4 methodes de derivation en Python",
        "Exposer une API REST (FastAPI) avec validation des donnees via Pydantic",
        "Afficher des graphiques interactifs avec Plotly.js (zoom, tooltip, export)",
        "Afficher les formules mathematiques en LaTeX via MathJax dans le navigateur",
        "Gerer proprement les erreurs : syntaxe invalide, intervalle incorrect, divergence",
        "Atteindre un temps de reponse < 2 secondes pour n <= 1000 subdivisions",
    ]:
        pdf.bullet(it)

    # ══════════════════════════════════════════
    #  PAGE 4 : Acteurs + Cas d'utilisation + UML
    # ══════════════════════════════════════════
    pdf.add_page()

    pdf.ch("4", "Acteurs et Cas d'Utilisation")

    pdf.sec("4.1  Description des acteurs")
    pdf.th(["Acteur", "Description", "Interactions avec le systeme"], [30, 70, 90])
    actors = [
        ("Etudiant", "Utilisateur principal de l'outil", "Saisit fonction, parametres, consulte resultats et graphiques"),
        ("Enseignant", "Utilisateur avance", "Cree des demonstrations, compare methodes, exporte resultats"),
        ("Systeme SymPy", "Composant interne", "Calcule valeur exacte, derivee symbolique, rendu LaTeX"),
        ("Systeme NumPy", "Composant interne", "Effectue calculs numeriques (tableaux, operations)"),
        ("Systeme SciPy", "Composant interne", "Applique methodes numeriques optimisees (simpson, trapezoid)"),
    ]
    for i, r in enumerate(actors):
        pdf.tr(list(r), [30, 70, 90], alt=(i % 2 == 0))
    pdf.ln(3)

    pdf.sec("4.2  Diagramme de cas d'utilisation (UML textuel)")
    pdf.code(
        "  +--------------------------------------------------------------+\n"
        "  |                    SYSTEME NumIntegra                        |\n"
        "  |                                                              |\n"
        "  |   [UC1] Saisir une fonction mathematique                     |\n"
        "  |   [UC2] Selectionner les methodes a comparer                 |\n"
        "  |   [UC3] Configurer les parametres [a,b], n, h, x0            |\n"
        "  |   [UC4] Calculer l'integrale numerique    <<include>> UC1    |\n"
        "  |   [UC5] Calculer la derivee numerique     <<include>> UC1    |\n"
        "  |   [UC6] Consulter le tableau comparatif   <<include>> UC4/5  |\n"
        "  |   [UC7] Visualiser les graphiques         <<include>> UC4/5  |\n"
        "  |   [UC8] Exporter les resultats en CSV     <<extend>>  UC6    |\n"
        "  |   [UC9] Afficher la solution exacte       <<include>> UC4/5  |\n"
        "  |                                                              |\n"
        "  +--------------------------------------------------------------+\n"
        "        ^                           ^\n"
        "        |                           |\n"
        "   [Etudiant]               [Enseignant]"
    )
    pdf.ln(1)

    pdf.sec("4.3  Description detaillee des cas d'utilisation principaux")

    pdf.subsec("UC4 - Calculer l'integrale numerique")
    pdf.th(["Champ", "Detail"], [45, 145])
    uc4 = [
        ("Acteur principal", "Etudiant / Enseignant"),
        ("Preconditions", "Fonction valide saisie, intervalle [a,b] correct avec a < b"),
        ("Declencheur", "L'utilisateur clique sur 'Calculer l'integrale'"),
        ("Scenario nominal", "1. Saisie f(x)  2. Choix methodes  3. Parametrage  4. Calcul  5. Affichage"),
        ("Postconditions", "Tableau comparatif affiche, graphique de l'aire trace"),
        ("Exceptions", "Fonction invalide -> message erreur | a >= b -> alerte utilisateur"),
    ]
    for i, r in enumerate(uc4):
        pdf.tr(list(r), [45, 145], alt=(i % 2 == 0))
    pdf.ln(2)

    pdf.subsec("UC5 - Calculer la derivee numerique")
    pdf.th(["Champ", "Detail"], [45, 145])
    uc5 = [
        ("Acteur principal", "Etudiant / Enseignant"),
        ("Preconditions", "Fonction valide saisie, point x0 fourni, pas h > 0"),
        ("Declencheur", "L'utilisateur clique sur 'Calculer la derivee'"),
        ("Scenario nominal", "1. Saisie f(x)  2. Saisie x0 et h  3. Choix methodes  4. Calcul  5. Affichage"),
        ("Postconditions", "Tableau des derivees affiche, graphique derivee exacte vs numerique"),
        ("Exceptions", "h <= 0 -> alerte | fonction non derivable en x0 -> message erreur"),
    ]
    for i, r in enumerate(uc5):
        pdf.tr(list(r), [45, 145], alt=(i % 2 == 0))
    pdf.ln(2)

    pdf.sec("4.4  Diagramme de sequence UML (UC4 - Integration)")
    pdf.code(
        "  Etudiant      Frontend (React)    API (FastAPI)   SymPy     NumPy/SciPy\n"
        "     |                |                  |             |            |\n"
        "     |-- saisit f(x) ->|                  |             |            |\n"
        "     |                |-- POST /integrate->|             |            |\n"
        "     |                |                  |-- parse f(x)->|            |\n"
        "     |                |                  |<-- LaTeX -----|            |\n"
        "     |                |                  |-- calcul exact------------>|\n"
        "     |                |                  |<-- valeur exacte 2.0 ------|  (SymPy)\n"
        "     |                |                  |-- methodes numeriques ----->|\n"
        "     |                |                  |<-- resultats + erreurs -----|  (NumPy/SciPy)\n"
        "     |                |<-- JSON response--|             |            |\n"
        "     |<-- affichage --|                  |             |            |\n"
        "     |   tableau +    |                  |             |            |\n"
        "     |   graphiques   |                  |             |            |"
    )

    # ══════════════════════════════════════════
    #  PAGE 5 : Fonctionnalités détaillées
    # ══════════════════════════════════════════
    pdf.add_page()

    pdf.ch("5", "Fonctionnalites Detaillees")

    pdf.sec("F1 - Saisie et validation de la fonction")
    pdf.body(
        "L'utilisateur saisit une expression mathematique en syntaxe Python dans un champ texte. "
        "SymPy parse, valide et affiche la fonction en LaTeX via MathJax. En cas d'erreur de "
        "syntaxe, un message explicite est affiche sans planter l'application."
    )
    for it in [
        "Syntaxe acceptee : x**2, sin(x), exp(-x), log(x), sqrt(x), cos(x), tan(x), abs(x)",
        "Affichage LaTeX en temps reel : sin(x) -> sin(x) rendu proprement",
        "Exemples precharges : sin(x), x**3 - x, exp(-x**2), 1/(1+x**2), x*cos(x)",
        "Message d'erreur clair et localise si la syntaxe est incorrecte",
    ]:
        pdf.bullet(it)
    pdf.ln(2)

    pdf.sec("F2 - Parametres de configuration")
    pdf.th(["Parametre", "Description", "Valeur par defaut", "Contrainte"], [35, 75, 35, 45])
    params = [
        ("a", "Borne inferieure de l'intervalle", "0", "a < b"),
        ("b", "Borne superieure de l'intervalle", "1", "b > a"),
        ("n", "Nombre de subdivisions", "100", "2 <= n <= 10000"),
        ("h", "Pas pour la derivation", "0.001", "h > 0"),
        ("x0", "Point de derivation", "1.0", "x0 dans R"),
    ]
    for i, r in enumerate(params):
        pdf.tr(list(r), [35, 75, 35, 45], alt=(i % 2 == 0))
    pdf.ln(3)

    pdf.sec("F3 - Module Integration Numerique  (6 methodes)")
    pdf.th(["Methode", "Bibliotheque", "Ordre O(h^k)", "Nb points requis"], [60, 65, 35, 30])
    int_rows = [
        ("Rectangle gauche / droit", "NumPy manuel", "O(h)",  "n"),
        ("Point milieu",             "NumPy manuel", "O(h2)", "n"),
        ("Methode des Trapezes",     "NumPy + SciPy trapezoid", "O(h2)", "n+1"),
        ("Regle de Simpson 1/3",     "SciPy : simpson()", "O(h4)", "n+1 (n pair)"),
        ("Regle de Simpson 3/8",     "NumPy manuel",    "O(h4)", "n+1 (n mult. 3)"),
        ("Gauss-Legendre",           "NumPy : leggauss()", "Tres eleve", "n noeuds"),
        ("Valeur exacte (ref.)",     "SymPy : integrate()", "Analytique", "---"),
    ]
    for i, r in enumerate(int_rows):
        pdf.tr(list(r), [60, 65, 35, 30], alt=(i % 2 == 0))
    pdf.ln(3)

    pdf.sec("F4 - Module Derivation Numerique  (4 methodes)")
    pdf.th(["Methode", "Formule", "Ordre", "Precision"], [45, 90, 22, 33])
    der_rows = [
        ("Forward (progressive)",  "[f(x+h) - f(x)] / h",            "O(h)",  "Faible"),
        ("Backward (retrograde)",  "[f(x) - f(x-h)] / h",            "O(h)",  "Faible"),
        ("Central (centree)",      "[f(x+h) - f(x-h)] / (2h)",       "O(h2)", "Bonne"),
        ("Derivee seconde",        "[f(x+h)-2f(x)+f(x-h)] / h2",     "O(h2)", "Bonne"),
        ("Derivee exacte (ref.)",  "SymPy : diff(f, x)",              "Exact", "Reference"),
    ]
    for i, r in enumerate(der_rows):
        pdf.tr(list(r), [45, 90, 22, 33], alt=(i % 2 == 0))
    pdf.ln(3)

    pdf.sec("F5 - Tableau comparatif des resultats")
    pdf.body(
        "Toutes les methodes selectionnees sont comparees dans un tableau unique. "
        "La meilleure methode (erreur minimale) est mise en evidence en vert. "
        "La valeur exacte SymPy constitue la reference absolue."
    )
    pdf.th(["Methode", "Valeur numerique", "Erreur absolue", "Erreur relative", "Temps (ms)"],
           [52, 35, 32, 32, 22])
    ex_rows = [
        ("Rectangle gauche",  "1.983542", "0.016458", "0.823 %", "0.3"),
        ("Trapezes (n=100)",  "1.999836", "0.000165", "0.008 %", "0.8"),
        ("Simpson 1/3",       "1.999999", "3.4e-7",   "0.00002%","0.5"),
        ("Gauss-Legendre",    "2.000000", "1.2e-14",  "6.0e-13%","0.3"),
        ("EXACTE (SymPy)",    "2.000000", "---",      "---",     "---"),
    ]
    for i, r in enumerate(ex_rows):
        pdf.tr(list(r), [52, 35, 32, 32, 22], alt=(i % 2 == 0))
    pdf.info_box("Exemple : integrale de sin(x) sur [0, pi]. La valeur exacte est 2.0")
    pdf.ln(1)

    pdf.sec("F6 - Visualisations graphiques")
    for it in [
        "Graphique 1 : Courbe de f(x) sur [a,b] avec l'aire sous la courbe coloree en bleu",
        "Graphique 2 : Visualisation des rectangles ou trapezes superposee a la courbe",
        "Graphique 3 : Courbe de convergence - log(erreur) en fonction de log(n)",
        "Graphique 4 : Derivee numerique vs derivee exacte (courbes superposees)",
        "Tous graphiques : interactifs (zoom, pan, tooltip au survol, export PNG)",
    ]:
        pdf.bullet(it)

    # ══════════════════════════════════════════
    #  PAGE 6 : Formules Mathématiques
    # ══════════════════════════════════════════
    pdf.add_page()

    pdf.ch("6", "Formules Mathematiques des Methodes")

    pdf.sec("6.1  Methodes d'Integration Numerique")
    pdf.body("Soit f une fonction continue sur [a, b], et n le nombre de subdivisions. On pose h = (b-a)/n "
             "et x_i = a + i*h pour i = 0, 1, ..., n.")
    pdf.ln(1)

    pdf.subsec("Rectangle gauche")
    pdf.formula("Formule", "I_n = h * SUM(i=0..n-1) f(x_i)")
    pdf.formula("Erreur", "E = -(b-a)/2 * h * f'(c)   avec c dans [a,b]")
    pdf.formula("Ordre", "O(h)  ->  si n double, erreur divisee par 2")
    pdf.ln(2)

    pdf.subsec("Methode des Trapezes")
    pdf.formula("Formule", "I_n = h/2 * [f(x_0) + 2*SUM(i=1..n-1) f(x_i) + f(x_n)]")
    pdf.formula("Erreur", "E = -(b-a)/12 * h2 * f''(c)   avec c dans [a,b]")
    pdf.formula("Ordre", "O(h2)  ->  si n double, erreur divisee par 4")
    pdf.ln(2)

    pdf.subsec("Regle de Simpson 1/3  (n pair)")
    pdf.formula("Formule", "I_n = h/3 * [f(x_0) + 4*f(x_1) + 2*f(x_2) + ... + 4*f(x_{n-1}) + f(x_n)]")
    pdf.formula("Coefficients", "Pattern : 1, 4, 2, 4, 2, ..., 4, 1")
    pdf.formula("Erreur", "E = -(b-a)/180 * h4 * f^(4)(c)   avec c dans [a,b]")
    pdf.formula("Ordre", "O(h4)  ->  si n double, erreur divisee par 16")
    pdf.ln(2)

    pdf.subsec("Quadrature de Gauss-Legendre  (n noeuds)")
    pdf.formula("Formule", "INT(a,b) f(x) dx  ~  (b-a)/2 * SUM(i=1..n) w_i * f(x_i)")
    pdf.formula("Noeuds x_i", "Racines du polynome de Legendre P_n(t) sur [-1, 1]")
    pdf.formula("Poids w_i", "w_i = 2 / [(1 - x_i2) * (P'_n(x_i))2]")
    pdf.formula("Changement var.", "t = (b-a)/2 * x + (a+b)/2  pour ramener sur [a,b]")
    pdf.info_box(
        "La methode de Gauss-Legendre est exacte pour tout polynome de degre <= 2n-1. "
        "Elle converge exponentiellement pour les fonctions analytiques (C-inf). "
        "C'est la methode la plus precise pour les fonctions regulieres."
    )
    pdf.ln(1)

    pdf.sec("6.2  Methodes de Derivation Numerique")
    pdf.body("Soit f differentiable en x0. On approche f'(x0) par differences finies avec le pas h > 0.")
    pdf.ln(1)

    pdf.subsec("Differences finies forward (progressives)")
    pdf.formula("Formule", "f'(x0)  ~  [f(x0 + h) - f(x0)] / h")
    pdf.formula("Developpement Taylor", "f(x0+h) = f(x0) + h*f'(x0) + h2/2*f''(x0) + O(h3)")
    pdf.formula("Erreur de troncature", "E = h/2 * f''(c)   ==>  ordre O(h)")
    pdf.ln(2)

    pdf.subsec("Differences finies centrales")
    pdf.formula("Formule", "f'(x0)  ~  [f(x0 + h) - f(x0 - h)] / (2h)")
    pdf.formula("Developpement Taylor", "Soustraction de f(x0+h) et f(x0-h) annule les termes O(h2)")
    pdf.formula("Erreur de troncature", "E = h2/6 * f'''(c)   ==>  ordre O(h2)")
    pdf.ln(2)

    pdf.subsec("Derivee seconde par differences centrales")
    pdf.formula("Formule", "f''(x0)  ~  [f(x0+h) - 2*f(x0) + f(x0-h)] / h2")
    pdf.formula("Erreur de troncature", "E = h2/12 * f^(4)(c)   ==>  ordre O(h2)")
    pdf.ln(2)

    pdf.sec("6.3  Synthese des ordres de convergence")
    pdf.body("Plus l'ordre k est grand dans O(h^k), plus la methode converge vite quand h -> 0 :")
    pdf.th(["Methode", "Ordre", "Diviser h par 2 divise l'erreur par..."], [75, 25, 90])
    conv = [
        ("Rectangle gauche / droit",  "O(h)",   "2   (erreur / 2)"),
        ("Point milieu / Trapezes",    "O(h2)",  "4   (erreur / 4)"),
        ("Simpson 1/3 et 3/8",         "O(h4)",  "16  (erreur / 16)"),
        ("Gauss-Legendre",             "O(h^2n)","Convergence exponentielle"),
        ("Difference forward/backward","O(h)",   "2   (erreur / 2)"),
        ("Difference centrale",        "O(h2)",  "4   (erreur / 4)"),
    ]
    for i, r in enumerate(conv):
        pdf.tr(list(r), [75, 25, 90], alt=(i % 2 == 0))

    # ══════════════════════════════════════════
    #  PAGE 7 : Maquettes Interface (Wireframes)
    # ══════════════════════════════════════════
    pdf.add_page()

    pdf.ch("7", "Maquettes de l'Interface (Wireframes)")

    pdf.sec("7.1  Page principale - Module Integration")
    pdf.code(
        " +================================================================+\n"
        " |  [NumIntegra]          Integration  |  Derivation        LOGO  |\n"
        " +================================================================+\n"
        " |  SAISIE DE LA FONCTION                                         |\n"
        " |  +-------------------------------+  Rendu LaTeX :              |\n"
        " |  |  f(x) = [ sin(x)           ] |  +-----------------------+  |\n"
        " |  +-------------------------------+  |    sin(x)  rendu      |  |\n"
        " |  Exemples : [sin(x)] [x^3-x] [exp(-x^2)] [1/(1+x^2)]        |  |\n"
        " |                                    +-----------------------+  |\n"
        " +----------------------------------------------------------------+\n"
        " |  PARAMETRES                                                     |\n"
        " |  Intervalle :  a = [ 0  ]   b = [ 3.14159 ]                    |\n"
        " |  Subdivisions :  n = [ 100 ]                                   |\n"
        " +----------------------------------------------------------------+\n"
        " |  METHODES A COMPARER                                           |\n"
        " |  [x] Rectangle G/D   [x] Trapezes   [x] Simpson 1/3           |\n"
        " |  [x] Gauss-Legendre  [ ] Simpson 3/8  [ ] Point milieu        |\n"
        " |                                                                |\n"
        " |            [   CALCULER L'INTEGRALE   ]                       |\n"
        " +----------------------------------------------------------------+\n"
        " |  RESULTATS                                                     |\n"
        " |  +----------------------------------------------+             |\n"
        " |  | Methode      | Valeur  | Err.Abs | Err.Rel  |             |\n"
        " |  |--------------+---------+---------+----------|             |\n"
        " |  | Rect. gauche | 1.9835  | 0.01646 | 0.82%    |             |\n"
        " |  | Trapezes     | 1.9998  | 0.00016 | 0.008%   |             |\n"
        " |  | Simpson 1/3  | 2.0000  | 3.4e-7  | 0.00002% |  <- MEILLEURE|\n"
        " |  | Gauss-Leg.   | 2.0000  | 1.2e-14 | ---      |  <- EXACTE  |\n"
        " |  | EXACTE SymPy | 2.0000  | ---     | ---      |             |\n"
        " |  +----------------------------------------------+             |\n"
        " |  [  Exporter CSV  ]                                           |\n"
        " +================================================================+"
    )

    pdf.sec("7.2  Zone graphiques")
    pdf.code(
        " +==========================+  +============================+\n"
        " |   COURBE f(x) + AIRE     |  |   CONVERGENCE (log scale)  |\n"
        " |                          |  |                            |\n"
        " |   ^  sin(x)              |  |  log(erreur)               |\n"
        " |1.0|  /--\\               |  |   0 |\\                     |\n"
        " |   | /    \\             |  |  -4 |  \\  Rect.            |\n"
        " |   |/  aire \\           |  |  -8 |   \\ Trap.           |\n"
        " |0.0|__________\\__       |  | -12 |    \\Simp.           |\n"
        " |   0          pi  x     |  | -16 |     ------ Gauss    |\n"
        " |  [Plotly - interactif] |  |     1  10  100  1000  n    |\n"
        " +==========================+  +============================+\n"
        "\n"
        " +==========================+  +============================+\n"
        " | VISUALISATION METHODE   |  |  DERIVEE NUMERIQUE vs EX. |\n"
        " |                          |  |                            |\n"
        " |  sin(x)                  |  |  f'(x) exacte  ------     |\n"
        " |  |    |-------|          |  |  forward ......            |\n"
        " |  |    | Trap. |          |  |  central - - -             |\n"
        " |  +----+-------+---       |  |                            |\n"
        " |  (rectangles affiches)   |  |  Erreur : forward > cent.  |\n"
        " +==========================+  +============================+"
    )

    pdf.sec("7.3  Page - Module Derivation")
    pdf.code(
        " +================================================================+\n"
        " |  [NumIntegra]          Integration  |  DERIVATION  (actif)    |\n"
        " +================================================================+\n"
        " |  SAISIE DE LA FONCTION                                         |\n"
        " |  f(x) = [ x**3 + 2*x          ]     Rendu : x^3 + 2x          |\n"
        " +----------------------------------------------------------------+\n"
        " |  PARAMETRES DE DERIVATION                                      |\n"
        " |  Point x0 = [ 2.0 ]        Pas h = [ 0.001 ]                  |\n"
        " +----------------------------------------------------------------+\n"
        " |  METHODES : [x] Forward  [x] Backward  [x] Central  [x] Ord.2 |\n"
        " |                                                                |\n"
        " |            [   CALCULER LA DERIVEE   ]                        |\n"
        " +----------------------------------------------------------------+\n"
        " |  RESULTATS    (f'(2) exacte = 14.0)                            |\n"
        " |  +----------------------------------+                          |\n"
        " |  | Methode    | f'(x0)   | Err.Abs |                          |\n"
        " |  |------------+----------+---------|                          |\n"
        " |  | Forward    | 14.00600 | 0.006   |                          |\n"
        " |  | Backward   | 13.99400 | 0.006   |                          |\n"
        " |  | Central    | 14.00000 | 1.0e-6  |  <- MEILLEURE            |\n"
        " |  | EXACTE     | 14.00000 | ---     |                          |\n"
        " |  +----------------------------------+                          |\n"
        " +================================================================+"
    )

    # ══════════════════════════════════════════
    #  PAGE 8 : Architecture
    # ══════════════════════════════════════════
    pdf.add_page()

    pdf.ch("8", "Architecture Technique")

    pdf.sec("8.1  Architecture generale (3 couches)")
    pdf.code(
        "  COUCHE PRESENTATION  (Navigateur Web)\n"
        "  +----------------------------------------------------+\n"
        "  |   React.js 18  +  Plotly.js  +  MathJax  +  TW    |\n"
        "  |   - Formulaire saisie f(x)                        |\n"
        "  |   - Selection methodes (cases a cocher)           |\n"
        "  |   - Tableau comparatif interactif                 |\n"
        "  |   - 4 graphiques Plotly interactifs               |\n"
        "  +--------------------+-------------------------------+\n"
        "                       |  HTTP REST (JSON)\n"
        "                       |  POST /integrate\n"
        "                       |  POST /derive\n"
        "                       v\n"
        "  COUCHE METIER  (Serveur Python)\n"
        "  +----------------------------------------------------+\n"
        "  |   FastAPI  +  Uvicorn  +  Pydantic                 |\n"
        "  |   +-----------+ +-----------+ +---------------+    |\n"
        "  |   |  SymPy    | |   SciPy   | |     NumPy     |    |\n"
        "  |   | parsing   | | trapezoid | | linspace      |    |\n"
        "  |   | integrate | | simpson   | | polynomial    |    |\n"
        "  |   | diff      | | quad      | | leggauss      |    |\n"
        "  |   | latex()   | |           | | array ops     |    |\n"
        "  |   +-----------+ +-----------+ +---------------+    |\n"
        "  +----------------------------------------------------+"
    )

    pdf.sec("8.2  Structure des fichiers")
    pdf.code(
        "numintegra/\n"
        "+-- backend/\n"
        "|   +-- main.py            <- FastAPI : routes, CORS, configuration\n"
        "|   +-- integration.py     <- 6 methodes d'integration numerique\n"
        "|   +-- derivation.py      <- 4 methodes de derivation numerique\n"
        "|   +-- symbolic.py        <- SymPy : parsing, valeurs exactes, LaTeX\n"
        "|   +-- schemas.py         <- Modeles Pydantic (validation entrees API)\n"
        "|   +-- requirements.txt\n"
        "|\n"
        "+-- frontend/\n"
        "|   +-- src/\n"
        "|       +-- App.jsx\n"
        "|       +-- components/\n"
        "|       |   +-- FunctionInput.jsx     <- Saisie + rendu LaTeX temps reel\n"
        "|       |   +-- ModuleSelector.jsx    <- Onglets Integration / Derivation\n"
        "|       |   +-- ParameterForm.jsx     <- Saisie [a,b], n, h, x0\n"
        "|       |   +-- MethodSelector.jsx    <- Cases a cocher des methodes\n"
        "|       |   +-- ResultsTable.jsx      <- Tableau comparatif + meilleur\n"
        "|       |   +-- FunctionPlot.jsx      <- Courbe f(x) + aire coloree\n"
        "|       |   +-- ConvergencePlot.jsx   <- log(erreur) vs log(n)\n"
        "|       |   +-- DerivativePlot.jsx    <- Derivee numerique vs exacte\n"
        "|       +-- services/\n"
        "|           +-- api.js                <- Appels HTTP axios vers backend\n"
        "|\n"
        "+-- README.md"
    )

    pdf.sec("8.3  Flux de donnees")
    pdf.th(["Etape", "Action", "Composant"], [12, 110, 68])
    flux = [
        ("1", "Utilisateur saisit f(x) et clique 'Calculer'", "Frontend -> FunctionInput"),
        ("2", "Frontend envoie POST /integrate avec JSON", "api.js -> FastAPI"),
        ("3", "Pydantic valide les donnees de la requete", "schemas.py"),
        ("4", "SymPy parse f(x), calcule valeur exacte et LaTeX", "symbolic.py"),
        ("5", "NumPy/SciPy calculent les methodes selectionnees", "integration.py"),
        ("6", "Erreurs calculees vs valeur exacte SymPy", "integration.py"),
        ("7", "Reponse JSON renvoyee au frontend", "FastAPI -> api.js"),
        ("8", "React met a jour le tableau et les graphiques Plotly", "ResultsTable + Plots"),
    ]
    for i, r in enumerate(flux):
        pdf.tr(list(r), [12, 110, 68], alt=(i % 2 == 0))

    # ══════════════════════════════════════════
    #  PAGE 9 : API REST
    # ══════════════════════════════════════════
    pdf.add_page()

    pdf.ch("9", "Specification de l'API REST")

    pdf.sec("9.1  POST /integrate  -  Calcul d'integration")
    pdf.th(["Champ", "Detail"], [40, 150])
    pdf.tr(["URL", "POST  http://localhost:8000/integrate"], [40, 150])
    pdf.tr(["Content-Type", "application/json"], [40, 150], alt=True)
    pdf.tr(["Reponse OK", "HTTP 200 + JSON"], [40, 150])
    pdf.tr(["Erreur", "HTTP 422 (validation) ou 400 (fonction invalide)"], [40, 150], alt=True)
    pdf.ln(2)

    pdf.set_font("Helvetica", "B", 9)
    pdf.cell(0, 5, "Requete JSON :", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(1)
    pdf.code(
        '{\n'
        '  "function" : "sin(x)",              // Expression Python valide\n'
        '  "a"        : 0,                     // Borne inferieure\n'
        '  "b"        : 3.14159265,            // Borne superieure  (b > a)\n'
        '  "n"        : 100,                   // Nombre de subdivisions\n'
        '  "methods"  : ["trapeze","simpson","gauss","rectangle_gauche"]\n'
        '}'
    )
    pdf.set_font("Helvetica", "B", 9)
    pdf.cell(0, 5, "Reponse JSON :", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(1)
    pdf.code(
        '{\n'
        '  "latex"    : "\\\\sin(x)",\n'
        '  "exact"    : 2.0,\n'
        '  "results"  : {\n'
        '    "rectangle_gauche" : {"value": 1.9835, "error_abs": 0.0165, "error_rel": 0.82, "time_ms": 0.3},\n'
        '    "trapeze"          : {"value": 1.9998, "error_abs": 1.65e-4,"error_rel": 0.008,"time_ms": 0.8},\n'
        '    "simpson"          : {"value": 1.9999, "error_abs": 3.4e-7, "error_rel": 1.7e-5,"time_ms": 0.5},\n'
        '    "gauss"            : {"value": 2.0000, "error_abs": 1.2e-14,"error_rel": 6e-13, "time_ms": 0.3}\n'
        '  },\n'
        '  "plot_data" : {"x": [0.0, 0.031, "..."], "y": [0.0, 0.031, "..."]}\n'
        '}'
    )

    pdf.sec("9.2  POST /derive  -  Calcul de derivation")
    pdf.set_font("Helvetica", "B", 9)
    pdf.cell(0, 5, "Requete JSON :", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(1)
    pdf.code(
        '{\n'
        '  "function" : "x**3 + 2*x",          // f(x)\n'
        '  "x0"       : 2.0,                    // Point de derivation\n'
        '  "h"        : 0.001,                  // Pas (h > 0)\n'
        '  "methods"  : ["forward","backward","central","order2"]\n'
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
        '    "forward"  : {"value": 14.006001, "error_abs": 6.0e-3},\n'
        '    "backward" : {"value": 13.994001, "error_abs": 6.0e-3},\n'
        '    "central"  : {"value": 14.000001, "error_abs": 1.0e-6},\n'
        '    "order2"   : {"value": 14.000000, "error_abs": 2.0e-8}\n'
        '  }\n'
        '}'
    )

    pdf.sec("9.3  GET /examples  -  Fonctions exemples precharges")
    pdf.code(
        'Reponse :\n'
        '{\n'
        '  "examples": [\n'
        '    {"label": "sin(x)",       "function": "sin(x)",       "a": 0,  "b": 3.14159},\n'
        '    {"label": "x^3 - x",      "function": "x**3 - x",     "a": -2, "b": 2},\n'
        '    {"label": "exp(-x^2)",     "function": "exp(-x**2)",   "a": -3, "b": 3},\n'
        '    {"label": "1/(1+x^2)",    "function": "1/(1+x**2)",   "a": 0,  "b": 1}\n'
        '  ]\n'
        '}'
    )

    # ══════════════════════════════════════════
    #  PAGE 10 : Contraintes + Risques
    # ══════════════════════════════════════════
    pdf.add_page()

    pdf.ch("10", "Contraintes Non-Fonctionnelles")

    pdf.sec("10.1  Performance")
    pdf.th(["Indicateur", "Exigence", "Condition"], [55, 50, 85])
    perf = [
        ("Temps de reponse API", "< 2 secondes", "n <= 1000 subdivisions, machine standard"),
        ("Temps de reponse API", "< 5 secondes", "n <= 10000 subdivisions"),
        ("Chargement frontend", "< 3 secondes", "Premiere ouverture dans le navigateur"),
        ("Rendu graphiques", "< 1 seconde", "Apres reception de la reponse JSON"),
    ]
    for i, r in enumerate(perf):
        pdf.tr(list(r), [55, 50, 85], alt=(i % 2 == 0))
    pdf.ln(3)

    pdf.sec("10.2  Compatibilite")
    for it in [
        "Navigateurs cibles : Chrome 100+, Firefox 100+, Edge 100+ (derniere version stable)",
        "Systemes : Windows 10/11, macOS 12+, Ubuntu 20.04+",
        "Python : version 3.11 minimum (utilisation de type hints modernes)",
        "Node.js : version 18 LTS minimum pour le frontend React",
    ]:
        pdf.bullet(it)
    pdf.ln(2)

    pdf.sec("10.3  Maintenabilite")
    for it in [
        "Le code backend est organise en modules independants (integration, derivation, symbolic)",
        "Chaque methode numerique est une fonction independante avec docstring",
        "L'API respecte les conventions REST (verbes HTTP, codes de statut corrects)",
        "Validation des entrees via Pydantic : aucun traitement sans donnees valides",
    ]:
        pdf.bullet(it)
    pdf.ln(2)

    pdf.sec("10.4  Securite")
    for it in [
        "Les expressions SymPy sont evaluees dans un environnement controle (pas d'exec/eval Python brut)",
        "CORS configure pour n'autoriser que l'origine frontend (localhost:3000)",
        "Taille maximale des requetes limitee a 1 Mo pour eviter les abus",
        "Timeout sur le calcul SymPy : 5 secondes maximum pour eviter les boucles infinies",
    ]:
        pdf.bullet(it)

    pdf.ch("11", "Gestion des Risques")

    pdf.th(["Risque identifie", "Impact", "Probabilite", "Mesure de mitigation"], [47, 20, 20, 103])
    risks = [
        ("Expression SymPy non evaluable (log(-1), 1/0)", "Haut", "Moyenne",
         "Try/except sur sympify + message d'erreur clair a l'utilisateur"),
        ("Divergence numerique (n trop grand, overflow)", "Haut", "Faible",
         "Limiter n a 10000, capturer numpy warnings, retourner NaN avec message"),
        ("Intervalle invalide (a >= b)", "Moyen", "Haute",
         "Validation Pydantic cote API avant tout calcul"),
        ("Temps de calcul Gauss trop long (n > 1000)", "Moyen", "Faible",
         "Limiter Gauss-Legendre a n <= 500 noeuds, sinon avertissement"),
        ("Incompatibilite versions bibliotheques", "Moyen", "Faible",
         "Fixer les versions exactes dans requirements.txt"),
        ("CORS bloque le frontend", "Faible", "Moyenne",
         "Configurer CORS dans FastAPI avec les origines autorisees"),
    ]
    for i, r in enumerate(risks):
        pdf.risk_row(*r, alt=(i % 2 == 0))

    # ══════════════════════════════════════════
    #  PAGE 11 : Planning + Validation
    # ══════════════════════════════════════════
    pdf.add_page()

    pdf.ch("12", "Planning de Realisation  (7 jours)")

    pdf.th(["Phase", "Taches detaillees", "Livrable", "Duree"], [20, 100, 45, 25])
    planning = [
        ("Phase 1", "Installation Python 3.11, Node.js 18, creation structure dossiers, git init",
         "Environnement pret", "Jour 1"),
        ("Phase 2", "Backend : implementation des 6 methodes d'integration + tests unitaires Python",
         "integration.py valide", "Jours 2-3"),
        ("Phase 3", "Backend : 4 methodes derivation + SymPy (parsing, exact, LaTeX) + API FastAPI",
         "API fonctionnelle", "Jour 4"),
        ("Phase 4", "Frontend : formulaire saisie, selection methodes, tableau comparatif React",
         "Interface de base", "Jour 5"),
        ("Phase 5", "Frontend : 4 graphiques Plotly (courbe, aire, convergence, derivee)",
         "Graphiques interactifs", "Jour 6"),
        ("Phase 6", "Integration finale, tests end-to-end, corrections bugs, redaction README",
         "Application finale", "Jour 7"),
    ]
    for i, r in enumerate(planning):
        pdf.tr(list(r), [20, 100, 45, 25], alt=(i % 2 == 0))
    pdf.ln(5)

    pdf.ch("13", "Criteres de Validation")

    pdf.sec("13.1  Tests fonctionnels")
    pdf.th(["Test", "Description", "Resultat attendu"], [10, 100, 80])
    tests = [
        ("T1", "Saisir sin(x) -> verifier rendu LaTeX", "Affichage sin(x) correct"),
        ("T2", "Integrer sin(x) sur [0, pi] -> verifier valeur", "Toutes methodes ~ 2.0"),
        ("T3", "Comparer erreurs des methodes", "Gauss < Simpson < Trapezes < Rectangle"),
        ("T4", "Deriver x**3 + 2x en x=2 -> verifier", "Toutes methodes ~ 14.0"),
        ("T5", "Courbe erreur vs n -> verifier decroissance", "log(erreur) decroissant"),
        ("T6", "Saisir fonction invalide '1/x**' -> erreur", "Message d'erreur affiche"),
        ("T7", "Entrer a >= b -> verifier validation", "Alerte 'a doit etre < b'"),
        ("T8", "Exporter CSV -> verifier fichier", "Fichier CSV telechargeable"),
    ]
    for i, r in enumerate(tests):
        pdf.tr(list(r), [10, 100, 80], alt=(i % 2 == 0))
    pdf.ln(3)

    pdf.sec("13.2  Criteres de performance")
    for it in [
        "Temps de reponse API < 2s pour n=100 (mesurage avec DevTools navigateur)",
        "Rendu Plotly < 1s apres reception JSON",
        "Pas d'erreur console JavaScript au chargement initial",
        "API retourne HTTP 200 sur toutes les requetes valides",
        "API retourne HTTP 422 sur toutes les requetes invalides (Pydantic)",
    ]:
        pdf.bullet(it)

    # ══════════════════════════════════════════
    #  PAGE 12 : Technologies + Glossaire
    # ══════════════════════════════════════════
    pdf.add_page()

    pdf.ch("14", "Technologies et Dependances")

    pdf.sec("14.1  Tableau des technologies")
    pdf.th(["Couche", "Technologie", "Version", "Role"], [28, 38, 20, 104])
    tech = [
        ("Backend",    "Python",         "3.11+",  "Langage principal cote serveur"),
        ("Backend",    "FastAPI",         "0.111",  "Framework web API REST performant"),
        ("Backend",    "Uvicorn",         "0.30",   "Serveur ASGI pour executer FastAPI"),
        ("Numerique",  "NumPy",           "1.26",   "Calculs numeriques, tableaux, ops matricielles"),
        ("Numerique",  "SciPy",           "1.13",   "Methodes : simpson(), trapezoid(), quad()"),
        ("Symbolique", "SymPy",           "1.12",   "Parsing, derivation, integration exacte, LaTeX"),
        ("Validation", "Pydantic",        "2.7",    "Validation et serialisation des donnees API"),
        ("Frontend",   "React.js",        "18.2",   "Interface utilisateur reactive"),
        ("Graphiques", "Plotly.js",       "2.27",   "Graphiques scientifiques interactifs"),
        ("Maths",      "MathJax",         "3.x",    "Rendu LaTeX dans le navigateur"),
        ("Style",      "TailwindCSS",     "3.4",    "Framework CSS utilitaire"),
        ("HTTP",       "Axios",           "1.6",    "Client HTTP pour appels API depuis React"),
    ]
    for i, r in enumerate(tech):
        pdf.tr(list(r), [28, 38, 20, 104], alt=(i % 2 == 0))
    pdf.ln(3)

    pdf.sec("14.2  Commandes d'installation et demarrage")
    pdf.code(
        "# === BACKEND ===\n"
        "cd backend\n"
        "pip install -r requirements.txt\n"
        "uvicorn main:app --reload --port 8000\n"
        "# Documentation API auto : http://localhost:8000/docs\n"
        "\n"
        "# === FRONTEND ===\n"
        "cd frontend\n"
        "npm install\n"
        "npm start\n"
        "# Application : http://localhost:3000\n"
        "\n"
        "# === requirements.txt ===\n"
        "fastapi==0.111.0\n"
        "uvicorn==0.30.0\n"
        "sympy==1.12\n"
        "scipy==1.13.0\n"
        "numpy==1.26.4\n"
        "pydantic==2.7.0"
    )

    pdf.ch("15", "Glossaire")

    terms = [
        ("Integration numerique",
         "Approximation de la valeur d'une integrale definie par une somme finie de termes "
         "(rectangles, trapezes, etc.). Utile quand la primitive de f n'est pas calculable analytiquement."),
        ("Derivation numerique",
         "Approximation de la derivee f'(x0) par des differences finies. Utilise les valeurs "
         "de f en des points proches de x0 pour estimer la pente de la tangente."),
        ("Differences finies",
         "Technique qui approche les derivees en remplacant les differentielles par des differences "
         "de valeurs de la fonction en points discrets espaces d'un pas h."),
        ("Ordre de convergence O(h^k)",
         "Mesure de la vitesse a laquelle l'erreur diminue quand le pas h tend vers 0. "
         "Un ordre O(h2) signifie que diviser h par 2 divise l'erreur par 4."),
        ("Pas h",
         "Ecart entre deux points consecutifs d'evaluation. Plus h est petit, plus le resultat "
         "est precis, mais le nombre de calculs augmente."),
        ("SymPy",
         "Bibliotheque Python de calcul symbolique. Permet de manipuler des expressions "
         "mathematiques exactes (sans erreur d'arrondi) : derivation, integration, simplification."),
        ("NumPy",
         "Bibliotheque Python pour le calcul numerique efficace. Fournit des tableaux "
         "multidimensionnels (ndarray) et des operations vectorisees tres rapides."),
        ("SciPy",
         "Bibliotheque Python construite sur NumPy qui fournit des algorithmes scientifiques "
         "avances : integration, optimisation, traitement du signal, algebre lineaire."),
        ("FastAPI",
         "Framework Python moderne pour creer des API REST. Genere automatiquement une "
         "documentation interactive (Swagger UI) et valide les donnees via Pydantic."),
        ("API REST",
         "Architecture de communication entre le frontend et le backend via HTTP. "
         "Les donnees sont echangees au format JSON."),
        ("Plotly.js",
         "Bibliotheque JavaScript de visualisation de donnees scientifiques. Produit des "
         "graphiques interactifs (zoom, survol, export) dans le navigateur."),
        ("LaTeX",
         "Langage de composition typographique pour les formules mathematiques. "
         "MathJax permet de l'afficher directement dans un navigateur web."),
    ]

    pdf.th(["Terme", "Definition"], [48, 142])
    for i, (term, defn) in enumerate(terms):
        self_fill = (i % 2 == 0)
        pdf.set_fill_color(240, 245, 255) if self_fill else pdf.set_fill_color(*pdf.WHITE)
        pdf.set_font("Helvetica", "B", 8.5)
        pdf.set_text_color(*pdf.NAVY)
        h_needed = max(6.5, pdf.get_string_width(defn) / 140 * 5.5 + 1)
        pdf.cell(48, h_needed, f" {term}", fill=True, border=1, align="L")
        pdf.set_font("Helvetica", "", 8.5)
        pdf.set_text_color(*pdf.TEXT)
        x_after = pdf.get_x()
        y_before = pdf.get_y()
        pdf.multi_cell(142, 5.5, f" {defn}", fill=True, border=1)
        pdf.set_text_color(*pdf.TEXT)

    # ── Sortie ────────────────────────────────
    out = r"c:\Users\HP\OneDrive\Bureau\MARIKO\PROJET_PERSO\Cahier_des_Charges_NumIntegra_v2.pdf"
    pdf.output(out)
    print(f"PDF genere : {out}")


if __name__ == "__main__":
    build()
