"""
Cahier des Charges NumIntegra v3
Stack actuelle : Python 3.13 + Flask + SymPy + SciPy + NumPy
               + HTML/CSS/JS + Plotly.js + MathJax
"""
from fpdf import FPDF


# -----------------------------------------------------------------------------
#  CLASSE BASE PDF
# -----------------------------------------------------------------------------
class CDC(FPDF):
    NAVY   = (15, 32, 64)
    BLUE   = (30, 100, 200)
    LBLUE  = (220, 235, 255)
    WHITE  = (255, 255, 255)
    TEXT   = (25, 25, 25)
    GRAY   = (110, 110, 110)
    GREEN  = (22, 163, 74)
    ORANGE = (194, 65, 12)
    RED    = (185, 28, 28)
    DGRAY  = (50, 50, 60)

    def header(self):
        self.set_fill_color(*self.NAVY)
        self.rect(0, 0, 210, 12, "F")
        self.set_fill_color(*self.BLUE)
        self.rect(0, 12, 210, 2, "F")
        self.set_font("Helvetica", "B", 8)
        self.set_text_color(*self.WHITE)
        self.set_xy(0, 1.5)
        self.cell(0, 9, "NumIntegra  |  Cahier des Charges Technique  |  MARIKO Lamine  |  2026", align="C")
        self.set_text_color(*self.TEXT)
        self.set_y(20)

    def footer(self):
        self.set_y(-12)
        self.set_fill_color(*self.NAVY)
        self.rect(0, self.get_y(), 210, 12, "F")
        self.set_font("Helvetica", "I", 7)
        self.set_text_color(*self.WHITE)
        self.cell(0, 12,
                  f"Page {self.page_no()}  |  NumIntegra -- Integration & Derivation Numerique  |  Analyse Numerique 2026",
                  align="C")

    # -- Chapitres / sections --------------------------------------------------
    def ch(self, num, title):
        self.ln(4)
        self.set_fill_color(*self.NAVY)
        self.set_text_color(*self.WHITE)
        self.set_font("Helvetica", "B", 11)
        self.cell(0, 9, f"   {num}.  {title.upper()}", fill=True,
                  new_x="LMARGIN", new_y="NEXT")
        self.ln(3)
        self.set_text_color(*self.TEXT)

    def sec(self, title):
        self.ln(2)
        self.set_font("Helvetica", "B", 9.5)
        self.set_text_color(*self.BLUE)
        self.cell(0, 6, f"  {title}", new_x="LMARGIN", new_y="NEXT")
        self.set_draw_color(*self.BLUE)
        self.set_line_width(0.4)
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

    # -- Corps de texte --------------------------------------------------------
    def body(self, text):
        self.set_font("Helvetica", "", 9)
        self.set_text_color(*self.TEXT)
        self.multi_cell(0, 5.3, text)
        self.ln(1.5)

    def bullet(self, text, level=1):
        self.set_font("Helvetica", "", 9)
        self.set_text_color(*self.TEXT)
        indent = (level - 1) * 6
        self.set_x(self.l_margin + indent)
        self.cell(5, 5.5, "-")
        self.set_x(self.l_margin + indent + 5)
        self.multi_cell(0, 5.5, text)

    def formula(self, label, expr):
        self.set_fill_color(243, 247, 255)
        self.set_font("Helvetica", "B", 8.5)
        self.set_text_color(*self.NAVY)
        self.cell(44, 7, f"  {label} :", fill=True, border="LTB")
        self.set_font("Courier", "", 9)
        self.set_text_color(*self.BLUE)
        self.cell(0, 7, f"  {expr}", fill=True, border="RTB",
                  new_x="LMARGIN", new_y="NEXT")
        self.set_text_color(*self.TEXT)

    def info_box(self, text):
        self.set_fill_color(232, 242, 255)
        self.set_draw_color(*self.BLUE)
        self.set_line_width(0.8)
        self.set_font("Helvetica", "I", 8.5)
        self.set_text_color(*self.NAVY)
        self.multi_cell(0, 5.5, f"  {text}", fill=True, border="L")
        self.set_line_width(0.2)
        self.set_draw_color(0, 0, 0)
        self.ln(2)

    # -- Tableaux --------------------------------------------------------------
    def kv(self, k, v):
        self.set_fill_color(*self.LBLUE)
        self.set_font("Helvetica", "B", 9)
        self.set_text_color(*self.NAVY)
        self.cell(52, 7, f"  {k}", fill=True, border="LTB")
        self.set_font("Helvetica", "", 9)
        self.set_text_color(*self.TEXT)
        self.cell(0, 7, f"  {v}", fill=True, border="RTB",
                  new_x="LMARGIN", new_y="NEXT")

    def th(self, cols, widths):
        self.set_fill_color(*self.NAVY)
        self.set_text_color(*self.WHITE)
        self.set_font("Helvetica", "B", 8.5)
        for c, w in zip(cols, widths):
            self.cell(w, 7, f" {c}", fill=True, border=1, align="C")
        self.ln()
        self.set_text_color(*self.TEXT)

    def tr(self, cells, widths, alt=False):
        self.set_fill_color(240, 246, 255) if alt else self.set_fill_color(*self.WHITE)
        self.set_font("Helvetica", "", 8.5)
        self.set_text_color(*self.TEXT)
        for cell, w in zip(cells, widths):
            self.cell(w, 6.5, f" {cell}", fill=True, border=1)
        self.ln()

    def code(self, text):
        self.set_fill_color(18, 26, 40)
        self.set_text_color(180, 210, 245)
        self.set_font("Courier", "", 7.5)
        self.multi_cell(0, 4.8, text, fill=True)
        self.set_text_color(*self.TEXT)
        self.ln(2)

    def risk_row(self, risque, impact, proba, mitigation, alt=False):
        self.set_fill_color(240, 246, 255) if alt else self.set_fill_color(*self.WHITE)
        self.set_font("Helvetica", "", 8)
        self.set_text_color(*self.TEXT)
        self.cell(46, 6.5, f" {risque}", fill=True, border=1)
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


# -----------------------------------------------------------------------------
#  CONSTRUCTION DU DOCUMENT
# -----------------------------------------------------------------------------
def build():
    pdf = CDC()
    pdf.set_auto_page_break(auto=True, margin=18)
    pdf.set_margins(15, 20, 15)

    # ==========================================================================
    #  PAGE DE COUVERTURE
    # ==========================================================================
    pdf.add_page()
    # Fond bleu marine
    pdf.set_fill_color(*pdf.NAVY)
    pdf.rect(0, 0, 210, 297, "F")
    pdf.set_fill_color(20, 60, 140)
    pdf.rect(0, 0, 210, 150, "F")

    # Bande decorative
    pdf.set_fill_color(*pdf.BLUE)
    pdf.rect(0, 148, 210, 4, "F")

    # Cadre blanc
    pdf.set_fill_color(*pdf.WHITE)
    pdf.rect(16, 90, 178, 130, "F")

    # Titre principal
    pdf.set_xy(16, 96)
    pdf.set_font("Helvetica", "B", 34)
    pdf.set_text_color(*pdf.NAVY)
    pdf.cell(178, 16, "NumIntegra", align="C", new_x="LMARGIN", new_y="NEXT")

    pdf.set_x(16)
    pdf.set_font("Helvetica", "", 12)
    pdf.set_text_color(*pdf.BLUE)
    pdf.cell(178, 8, "Outil d'Integration & Derivation Numerique Interactif",
             align="C", new_x="LMARGIN", new_y="NEXT")

    # Trait separateur
    pdf.set_fill_color(*pdf.BLUE)
    pdf.rect(36, pdf.get_y() + 5, 138, 1.5, "F")
    pdf.ln(14)

    # Titre document
    pdf.set_x(16)
    pdf.set_font("Helvetica", "B", 14)
    pdf.set_text_color(*pdf.NAVY)
    pdf.cell(178, 9, "CAHIER DES CHARGES  --  VERSION COMPLETE", align="C",
             new_x="LMARGIN", new_y="NEXT")
    pdf.ln(4)

    # Auteur
    pdf.set_x(16)
    pdf.set_font("Helvetica", "B", 10.5)
    pdf.set_text_color(*pdf.BLUE)
    pdf.cell(178, 7, "Etudiant : MARIKO Lamine", align="C",
             new_x="LMARGIN", new_y="NEXT")
    pdf.set_x(16)
    pdf.set_font("Helvetica", "", 9)
    pdf.set_text_color(100, 110, 140)
    pdf.cell(178, 6, "Projet Academique  |  Cours d'Analyse Numerique  |  Annee 2026",
             align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(10)

    # Badges technologies
    badges = [
        ("Python 3.13", (30, 100, 200)),
        ("Flask",       (70, 130, 60)),
        ("SymPy",       (155, 89, 182)),
        ("SciPy",       (39, 120, 60)),
        ("NumPy",       (30, 120, 180)),
    ]
    x0 = 20
    for name, col in badges:
        pdf.set_fill_color(*col)
        pdf.set_text_color(*pdf.WHITE)
        pdf.set_font("Helvetica", "B", 8)
        pdf.set_x(x0)
        pdf.cell(32, 8, name, fill=True, align="C")
        x0 += 35

    # Bas de page couverture
    pdf.set_y(255)
    pdf.set_x(16)
    pdf.set_font("Helvetica", "", 8)
    pdf.set_text_color(160, 190, 240)
    pdf.cell(178, 6,
             "Stack : Python 3.13  |  Flask 3.x  |  SymPy  |  SciPy  |  NumPy  |  Plotly.js  |  MathJax",
             align="C")
    pdf.set_y(264)
    pdf.set_x(16)
    pdf.cell(178, 6, "Demarrage en une commande :  py -3.13 app.py  ->  http://localhost:5000",
             align="C")

    # ==========================================================================
    #  TABLE DES MATIERES
    # ==========================================================================
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 14)
    pdf.set_text_color(*pdf.NAVY)
    pdf.cell(0, 10, "TABLE DES MATIERES", align="C",
             new_x="LMARGIN", new_y="NEXT")
    pdf.set_fill_color(*pdf.BLUE)
    pdf.rect(15, pdf.get_y(), 180, 1.5, "F")
    pdf.ln(7)

    toc = [
        ("1.",  "Presentation du Projet",                        "3"),
        ("2.",  "Contexte et Justification Pedagogique",         "3"),
        ("3.",  "Objectifs",                                     "3"),
        ("4.",  "Acteurs et Cas d'Utilisation (UML)",            "4"),
        ("5.",  "Fonctionnalites Detaillees",                    "5"),
        ("6.",  "Formules Mathematiques des Methodes",           "6"),
        ("7.",  "Maquettes de l'Interface",                      "7"),
        ("8.",  "Architecture Technique",                        "8"),
        ("9.",  "Specification de l'API REST",                   "9"),
        ("10.", "Contraintes Non-Fonctionnelles",                "10"),
        ("11.", "Gestion des Risques",                          "10"),
        ("12.", "Planning de Realisation",                      "11"),
        ("13.", "Criteres de Validation et Tests",              "11"),
        ("14.", "Technologies et Dependances",                  "12"),
        ("15.", "Glossaire",                                    "12"),
    ]
    for num, title, page in toc:
        pdf.set_font("Helvetica", "B", 9)
        pdf.set_text_color(*pdf.NAVY)
        pdf.cell(13, 7, num)
        pdf.set_font("Helvetica", "", 9)
        pdf.set_text_color(*pdf.TEXT)
        w_t = pdf.get_string_width(title)
        pdf.cell(w_t + 2, 7, title)
        dots_w = 163 - 13 - w_t - 2 - 10
        pdf.set_text_color(*pdf.GRAY)
        pdf.cell(dots_w, 7, "." * int(dots_w / 1.9), align="L")
        pdf.set_font("Helvetica", "B", 9)
        pdf.set_text_color(*pdf.BLUE)
        pdf.cell(10, 7, page, align="R", new_x="LMARGIN", new_y="NEXT")

    # ==========================================================================
    #  PAGE 3 -- Presentation + Contexte + Objectifs
    # ==========================================================================
    pdf.add_page()

    pdf.ch("1", "Presentation du Projet")
    pdf.kv("Titre",         "NumIntegra -- Outil d'Integration & Derivation Numerique")
    pdf.kv("Auteur",        "MARIKO Lamine")
    pdf.kv("Contexte",      "Projet Academique -- Cours d'Analyse Numerique (2026)")
    pdf.kv("Bibliotheques", "NumPy 1.26  |  SciPy 1.13  |  SymPy 1.12")
    pdf.kv("Backend",       "Python 3.13  |  Flask 3.x  (serveur web leger)")
    pdf.kv("Frontend",      "HTML5 / CSS3 / JavaScript  |  Plotly.js  |  MathJax 3")
    pdf.kv("Demarrage",     "py -3.13 app.py  ->  http://localhost:5000")
    pdf.kv("Architecture",  "Monolithique Flask : API REST + rendu HTML en une seule app")
    pdf.ln(2)

    pdf.ch("2", "Contexte et Justification Pedagogique")
    pdf.body(
        "L'analyse numerique est une discipline fondamentale en mathematiques appliquees. "
        "Elle permet d'approcher la solution de problemes continus (integrales, derivees) "
        "par des calculs discrets effectues par ordinateur. Les etudiants doivent comprendre "
        "non seulement les formules, mais aussi leurs differences de precision, de convergence "
        "et leur comportement en fonction des parametres.\n\n"
        "NumIntegra est une application web interactive qui permet a l'etudiant de saisir "
        "une fonction f(x), de choisir ses methodes numeriques, et d'observer instantanement "
        "les resultats avec leur comparaison a la solution exacte fournie par SymPy. "
        "L'application fonctionne avec une seule commande, sans configuration complexe."
    )
    pdf.info_box(
        "NumIntegra n'est pas un simple calculateur : c'est un outil pedagogique qui rend "
        "visible l'erreur numerique, la convergence, et l'impact des parametres n et h "
        "sur la precision des resultats."
    )

    pdf.ch("3", "Objectifs")
    pdf.sec("Objectifs pedagogiques")
    for it in [
        "Visualiser le principe de l'integration numerique (aires sous la courbe)",
        "Comparer la precision des methodes : rectangles < trapezes < Simpson < Gauss",
        "Observer l'impact du nombre de subdivisions n sur l'erreur absolue",
        "Confronter valeur numerique et solution analytique exacte (SymPy)",
        "Comprendre la convergence via une courbe log(erreur) = f(log(n))",
        "Visualiser la derivee numerique vs derivee exacte et la tangente au point x0",
    ]:
        pdf.bullet(it)
    pdf.ln(2)
    pdf.sec("Objectifs techniques")
    for it in [
        "Implementer 6 methodes d'integration et 4 methodes de derivation en Python pur",
        "Exposer une API REST via Flask avec gestion des erreurs",
        "Afficher des graphiques scientifiques interactifs avec Plotly.js",
        "Rendre les formules mathematiques en LaTeX via MathJax dans le navigateur",
        "Demarrer l'application avec une seule commande (pas de npm, pas de Node.js)",
        "Repondre en moins de 2 secondes pour n <= 1000 subdivisions",
    ]:
        pdf.bullet(it)

    # ==========================================================================
    #  PAGE 4 -- Acteurs + UML
    # ==========================================================================
    pdf.add_page()

    pdf.ch("4", "Acteurs et Cas d'Utilisation")

    pdf.sec("4.1  Acteurs du systeme")
    pdf.th(["Acteur", "Role", "Interactions"], [30, 60, 100])
    actors = [
        ("Etudiant",       "Utilisateur principal",   "Saisit f(x), parametres, consulte resultats et graphiques"),
        ("Enseignant",     "Utilisateur avance",      "Cree des demonstrations, compare methodes, exporte CSV"),
        ("Flask (serveur)","Composant interne",       "Receptionne les requetes HTTP, orchestre les calculs"),
        ("SymPy",          "Composant interne",       "Parse f(x), calcule valeur exacte, rendu LaTeX"),
        ("NumPy/SciPy",    "Composant interne",       "Effectue les calculs numeriques de chaque methode"),
    ]
    for i, r in enumerate(actors):
        pdf.tr(list(r), [30, 60, 100], alt=(i % 2 == 0))
    pdf.ln(3)

    pdf.sec("4.2  Diagramme de cas d'utilisation")
    pdf.code(
        "  +--------------------------------------------------------------+\n"
        "  |                    SYSTEME  NumIntegra                       |\n"
        "  |                                                              |\n"
        "  |   [UC1] Saisir une fonction mathematique                    |\n"
        "  |   [UC2] Selectionner les methodes a comparer                |\n"
        "  |   [UC3] Configurer les parametres a, b, n / x0, h          |\n"
        "  |   [UC4] Calculer l'integrale numerique  <<include>> UC1-3   |\n"
        "  |   [UC5] Calculer la derivee numerique   <<include>> UC1-3   |\n"
        "  |   [UC6] Consulter le tableau comparatif <<include>> UC4/5   |\n"
        "  |   [UC7] Visualiser les graphiques        <<include>> UC4/5  |\n"
        "  |   [UC8] Exporter les resultats en CSV    <<extend>>  UC6    |\n"
        "  |   [UC9] Afficher la solution exacte SymPy<<include>> UC4/5  |\n"
        "  +--------------------------------------------------------------+\n"
        "        ^                            ^\n"
        "        |                            |\n"
        "   [Etudiant]                 [Enseignant]"
    )

    pdf.sec("4.3  Description des cas d'utilisation principaux")

    pdf.subsec("UC4 -- Calculer l'integrale numerique")
    pdf.th(["Champ", "Detail"], [45, 145])
    uc4 = [
        ("Acteur principal",  "Etudiant / Enseignant"),
        ("Preconditions",     "f(x) valide, intervalle [a,b] correct avec a < b, n >= 2"),
        ("Declencheur",       "Clic sur le bouton 'Calculer' (mode Integration)"),
        ("Scenario nominal",  "1.Saisie f(x)  2.Choix methodes  3.Param. a,b,n  4.Calcul  5.Affichage"),
        ("Postconditions",    "Tableau comparatif + 4 graphiques Plotly affiches"),
        ("Exceptions",        "Fonction invalide ? message erreur | a>=b ? alerte"),
    ]
    for i, r in enumerate(uc4):
        pdf.tr(list(r), [45, 145], alt=(i % 2 == 0))
    pdf.ln(2)

    pdf.subsec("UC5 -- Calculer la derivee numerique")
    pdf.th(["Champ", "Detail"], [45, 145])
    uc5 = [
        ("Acteur principal",  "Etudiant / Enseignant"),
        ("Preconditions",     "f(x) valide, x0 fourni, h > 0"),
        ("Declencheur",       "Clic sur 'Calculer' (mode Derivation)"),
        ("Scenario nominal",  "1.Saisie f(x)  2.Saisie x0, h  3.Methodes  4.Calcul  5.Affichage"),
        ("Postconditions",    "Tableau derives + graphique f'(x) exacte vs numerique"),
        ("Exceptions",        "h <= 0 ? alerte | fonction non derivable en x0 ? message"),
    ]
    for i, r in enumerate(uc5):
        pdf.tr(list(r), [45, 145], alt=(i % 2 == 0))
    pdf.ln(2)

    pdf.sec("4.4  Diagramme de sequence (UC4 -- Integration numerique)")
    pdf.code(
        "  Utilisateur    Navigateur (JS)     Flask (app.py)    SymPy     NumPy/SciPy\n"
        "      |                |                   |              |            |\n"
        "      |-- saisit f(x)->|                   |              |            |\n"
        "      |-- clique      ->|                   |              |            |\n"
        "      |                |-- POST /api/inte ->|              |            |\n"
        "      |                |                   |-- parse f(x)->|            |\n"
        "      |                |                   |<- LaTeX ------|            |\n"
        "      |                |                   |-- exact int. ------------>|\n"
        "      |                |                   |<- exact = 2.0 ------------|  (SymPy)\n"
        "      |                |                   |-- methodes numeriques ---->|\n"
        "      |                |                   |<- resultats + erreurs -----|  (NumPy/SciPy)\n"
        "      |                |<-- JSON 200 -------|              |            |\n"
        "      |<- graphiques --|                   |              |            |\n"
        "      |   + tableau    |                   |              |            |"
    )

    # ==========================================================================
    #  PAGE 5 -- Fonctionnalites
    # ==========================================================================
    pdf.add_page()

    pdf.ch("5", "Fonctionnalites Detaillees")

    pdf.sec("F1 -- Saisie et validation de la fonction")
    pdf.body(
        "L'utilisateur saisit une expression mathematique en syntaxe Python. "
        "SymPy la parse avec sympify() dans un environnement securise, "
        "puis la convertit en LaTeX affiche via MathJax dans le navigateur. "
        "Un message d'erreur clair est affiche en cas de syntaxe invalide."
    )
    for it in [
        "Syntaxe acceptee : sin(x), cos(x), exp(x), log(x), sqrt(x), x**2, abs(x), tan(x)",
        "Exemples precharges : sin(x), x**3-x, exp(-x**2), 1/(1+x**2), x*cos(x), sqrt(1-x**2)",
        "Affichage LaTeX en temps reel via MathJax 3",
        "Securite : sympify() dans namespace controle, jamais eval() Python brut",
    ]:
        pdf.bullet(it)
    pdf.ln(2)

    pdf.sec("F2 -- Parametres de configuration")
    pdf.th(["Parametre", "Description", "Valeur par defaut", "Contrainte"], [35, 76, 34, 45])
    params = [
        ("a",  "Borne inferieure de l'intervalle", "0",         "a < b"),
        ("b",  "Borne superieure de l'intervalle", "pi ~ 3.14", "b > a"),
        ("n",  "Nombre de subdivisions (slider)",  "100",       "2 <= n <= 10000"),
        ("h",  "Pas pour la derivation numerique", "0.001",     "h > 0"),
        ("x0", "Point d'evaluation de la derivee", "1.0",       "x0 dans R"),
    ]
    for i, r in enumerate(params):
        pdf.tr(list(r), [35, 76, 34, 45], alt=(i % 2 == 0))
    pdf.ln(3)

    pdf.sec("F3 -- Module Integration Numerique  (6 methodes)")
    pdf.th(["Methode", "Implementation", "Ordre O(h^k)", "Contrainte n"], [58, 65, 30, 37])
    int_m = [
        ("Rectangle gauche",      "NumPy manuel",           "O(h)",   "aucune"),
        ("Rectangle droit",       "NumPy manuel",           "O(h)",   "aucune"),
        ("Point milieu",          "NumPy manuel",           "O(h2)",  "aucune"),
        ("Methode des Trapezes",  "SciPy trapezoid()",      "O(h2)",  "aucune"),
        ("Regle de Simpson 1/3",  "SciPy simpson()",        "O(h4)",  "n pair"),
        ("Regle de Simpson 3/8",  "NumPy manuel",           "O(h4)",  "n mult. 3"),
        ("Gauss-Legendre",        "NumPy leggauss()",       "O(h^2n)","n <= 500"),
        ("Valeur exacte (ref.)",  "SymPy integrate()",      "Exacte", "--"),
    ]
    for i, r in enumerate(int_m):
        pdf.tr(list(r), [58, 65, 30, 37], alt=(i % 2 == 0))
    pdf.ln(3)

    pdf.sec("F4 -- Module Derivation Numerique  (4 methodes + exacte)")
    pdf.th(["Methode", "Formule discrete", "Ordre", "Usage"], [42, 88, 22, 38])
    der_m = [
        ("Forward -- O(h)",    "[f(x+h) - f(x)] / h",            "O(h)",  "Approximation rapide"),
        ("Backward -- O(h)",   "[f(x) - f(x-h)] / h",            "O(h)",  "Approximation rapide"),
        ("Central -- O(h2)",   "[f(x+h) - f(x-h)] / (2h)",       "O(h2)", "Precision accrue"),
        ("Derivee seconde",   "[f(x+h)-2f(x)+f(x-h)] / h2",     "O(h2)", "Courbure locale"),
        ("Exacte SymPy",      "diff(f, x) evalue en x0",        "Exacte","Reference"),
    ]
    for i, r in enumerate(der_m):
        pdf.tr(list(r), [42, 88, 22, 38], alt=(i % 2 == 0))
    pdf.ln(3)

    pdf.sec("F5 -- Tableau comparatif et meilleure methode")
    pdf.body(
        "Toutes les methodes selectionnees sont comparees dans un tableau unique. "
        "La meilleure methode (erreur absolue minimale) est mise en evidence en vert. "
        "La valeur exacte SymPy sert de reference absolue."
    )
    pdf.th(["Methode", "Valeur num.", "Err. abs.", "Err. rel.", "Temps (ms)"],
           [55, 32, 30, 30, 22])
    ex_r = [
        ("Rectangle gauche", "1.9835", "0.0165", "0.82 %",  "0.3"),
        ("Trapezes (n=100)",  "1.9998", "1.6e-4", "0.008 %", "0.8"),
        ("Simpson 1/3",       "1.9999", "3.4e-7", "1.7e-5 %","0.5"),
        ("Gauss-Legendre",    "2.0000", "8.9e-15","4.4e-13%","0.3"),
        ("EXACTE (SymPy)",    "2.0000", "--",      "--",       "--"),
    ]
    for i, r in enumerate(ex_r):
        pdf.tr(list(r), [55, 32, 30, 30, 22], alt=(i % 2 == 0))
    pdf.info_box("Exemple : integrale de sin(x) sur [0, pi]. Valeur exacte = 2.0")

    pdf.sec("F6 -- Visualisations graphiques (4 graphiques Plotly)")
    for it in [
        "Graphique 1 : Courbe de f(x) avec aire coloree sous la courbe (intervalle [a,b])",
        "Graphique 2 : Visualisation de la methode (rectangles/trapezes superposes a f(x))",
        "Graphique 3 : Courbe de convergence log(erreur) vs log(n) pour toutes les methodes",
        "Graphique 4 : Comparaison des erreurs absolues (barre logarithmique)",
        "Mode Derivation -- Graphique 1 : f(x) avec la tangente au point x0",
        "Mode Derivation -- Graphique 2 : f'(x) exacte vs f'(x) numerique centrale",
        "Tous graphiques : interactifs (zoom, pan, tooltip, export image PNG)",
    ]:
        pdf.bullet(it)

    # ==========================================================================
    #  PAGE 6 -- Formules Mathematiques
    # ==========================================================================
    pdf.add_page()

    pdf.ch("6", "Formules Mathematiques des Methodes")

    pdf.sec("6.1  Methodes d'Integration Numerique")
    pdf.body("Soit f continue sur [a, b], n le nombre de subdivisions, h = (b-a)/n, x_i = a + i*h.")
    pdf.ln(1)

    pdf.subsec("Rectangle gauche")
    pdf.formula("Formule",        "I_n = h * SUM(i=0..n-1) f(x_i)   avec x_i = a + i*h")
    pdf.formula("Erreur globale", "E = -(b-a)/2 * h * f'(c)   (c dans [a,b])")
    pdf.formula("Ordre",          "O(h)  :  doublement de n  ->  erreur divisee par 2")
    pdf.ln(2)

    pdf.subsec("Methode des Trapezes")
    pdf.formula("Formule",        "I_n = h/2 * [f(x_0) + 2*SUM(i=1..n-1) f(x_i) + f(x_n)]")
    pdf.formula("Erreur globale", "E = -(b-a)/12 * h2 * f''(c)")
    pdf.formula("Ordre",          "O(h2)  :  doublement de n  ->  erreur divisee par 4")
    pdf.ln(2)

    pdf.subsec("Regle de Simpson 1/3  (n pair obligatoire)")
    pdf.formula("Formule",        "I_n = h/3 * [f(x_0) + 4f(x_1) + 2f(x_2) + 4f(x_3) + ... + f(x_n)]")
    pdf.formula("Coefficients",   "Pattern : 1, 4, 2, 4, 2, ..., 4, 1")
    pdf.formula("Erreur globale", "E = -(b-a)/180 * h4 * f^(4)(c)")
    pdf.formula("Ordre",          "O(h4)  :  doublement de n  ->  erreur divisee par 16")
    pdf.ln(2)

    pdf.subsec("Quadrature de Gauss-Legendre  (n noeuds)")
    pdf.formula("Transformation", "t -> x : x = (b-a)/2 * t + (a+b)/2  pour t dans [-1, 1]")
    pdf.formula("Formule",        "INT(a,b) f(x)dx  ~  (b-a)/2 * SUM(i=1..n) w_i * f(x_i)")
    pdf.formula("Noeuds x_i",     "Zeros du polynome de Legendre P_n(t) sur [-1, 1]")
    pdf.formula("Poids w_i",      "w_i = 2 / [(1 - x_i^2) * (P'_n(x_i))^2]")
    pdf.info_box(
        "Gauss-Legendre est exacte pour tout polynome de degre <= 2n-1. "
        "Elle converge exponentiellement pour les fonctions analytiques (C-inf). "
        "C'est la methode la plus precise pour les fonctions regulieres."
    )

    pdf.sec("6.2  Methodes de Derivation par Differences Finies")
    pdf.body("Soit f differentiable en x0. On approche f'(x0) avec le pas h > 0.")
    pdf.ln(1)

    pdf.subsec("Differences forward (progressives)")
    pdf.formula("Formule",   "f'(x0) ~  [f(x0+h) - f(x0)] / h")
    pdf.formula("Taylor",    "f(x0+h) = f(x0) + h*f'(x0) + h2/2*f''(x0) + O(h3)")
    pdf.formula("Erreur",    "E = h/2 * f''(c)  =>  ordre O(h)")
    pdf.ln(2)

    pdf.subsec("Differences centrales  (precisees d'ordre 2)")
    pdf.formula("Formule",   "f'(x0) ~  [f(x0+h) - f(x0-h)] / (2h)")
    pdf.formula("Taylor",    "Soustraction f(x0+h) - f(x0-h) annule les termes O(h2)")
    pdf.formula("Erreur",    "E = h2/6 * f'''(c)  =>  ordre O(h2)")
    pdf.ln(2)

    pdf.subsec("Derivee seconde par differences centrales")
    pdf.formula("Formule",   "f''(x0) ~  [f(x0+h) - 2*f(x0) + f(x0-h)] / h2")
    pdf.formula("Erreur",    "E = h2/12 * f^(4)(c)  =>  ordre O(h2)")
    pdf.ln(2)

    pdf.sec("6.3  Resume des ordres de convergence")
    pdf.th(["Methode", "Ordre", "Diviser n par 2 => erreur divisee par..."], [74, 26, 90])
    conv = [
        ("Rectangle gauche / droit",  "O(h)",   "2"),
        ("Point milieu / Trapezes",    "O(h2)",  "4"),
        ("Simpson 1/3 et 3/8",         "O(h4)",  "16"),
        ("Gauss-Legendre",             "O(h^2n)","Convergence exponentielle"),
        ("Differences forward/backward","O(h)",  "2"),
        ("Differences centrales",      "O(h2)",  "4"),
    ]
    for i, r in enumerate(conv):
        pdf.tr(list(r), [74, 26, 90], alt=(i % 2 == 0))

    # ==========================================================================
    #  PAGE 7 -- Maquettes
    # ==========================================================================
    pdf.add_page()

    pdf.ch("7", "Maquettes de l'Interface (Wireframes)")

    pdf.sec("7.1  Layout general -- Sidebar + Zone de contenu")
    pdf.code(
        " +=======================+=============================================+\n"
        " |   SIDEBAR (295px)     |   ZONE PRINCIPALE (scrollable)             |\n"
        " |-----------------------|---------------------------------------------||\n"
        " |  [INT] NumIntegra       |   f(x) = sin(x)   [LaTeX rendu]            |\n"
        " |  MARIKO Lamine 2026   |                                             |\n"
        " |  -------------------- |  [Metrics cards]                            |\n"
        " |  Mode :               |  [Trapez: 1.9998] [Simpson: 2.0000?]      |\n"
        " |  [INT Integration] [d/dx]  |  [Gauss: 2.0000 ] [EXACTE: 2.0000 ?]    |\n"
        " |                       |                                             |\n"
        " |  f(x) = [sin(x)     ] |  +------------------+------------------+   |\n"
        " |  Ex :  [sin(x)     ?] |  | Courbe f(x)+aire | Approximation    |   |\n"
        " |                       |  |   Plotly          |   Plotly         |   |\n"
        " |  Parametres           |  +------------------+------------------+   |\n"
        " |  a=[0] b=[pi] n=[100]  |                                             |\n"
        " |  n ===o=========] 100 |  Convergence erreur vs n (log-log)          |\n"
        " |                       |  +--------------------------------------+   |\n"
        " |  Methodes :           |  |  log(err) Simpson Simpson38          |   |\n"
        " |  [? Trapez]  [? Simp] |  |  log(err) Trapezes     Gauss        |   |\n"
        " |  [? Gauss]   [  Rect] |  +--------------------------------------+   |\n"
        " |                       |                                             |\n"
        " |  [? Calculer       ]  |  Barre d'erreurs + Tableau comparatif CSV  |\n"
        " +=======================+=============================================+"
    )

    pdf.sec("7.2  Mode Derivation")
    pdf.code(
        " +=======================+=============================================+\n"
        " |  Mode : [INT] [d/dx actif] |   f(x) = sin(x)   f'(x) = cos(x)          |\n"
        " |                       |                                             |\n"
        " |  f(x) = [sin(x)     ] |  [Forward:0.5408] [Central:0.5403?]       |\n"
        " |  x0 = [1.0]  h=[0.001]|  [Backward:0.5399] [EXACTE: 0.5403 ?]   |\n"
        " |                       |                                             |\n"
        " |  Methodes :           |  +------------------+------------------+   |\n"
        " |  [? Forward  O(h) ]   |  | f(x) + tangente  | f'(x) exacte    |   |\n"
        " |  [? Backward O(h) ]   |  | en x0 (en rose)  | vs numerique    |   |\n"
        " |  [? Central  O(h2)]   |  |     Plotly        |   Plotly        |   |\n"
        " |  [? Derivee 2de   ]   |  +------------------+------------------+   |\n"
        " |                       |                                             |\n"
        " |  [? Calculer       ]  |  Barre erreurs + Tableau derivees          |\n"
        " +=======================+=============================================+"
    )

    pdf.sec("7.3  Charte graphique")
    pdf.th(["Element",    "Valeur"], [60, 130])
    design = [
        ("Fond principal",    "#0b1120  (bleu nuit tres sombre)"),
        ("Sidebar",           "#0f1b2d  (bleu nuit)"),
        ("Cartes",            "#162032  (bleu ardoise)"),
        ("Texte principal",   "#e2e8f0  (blanc casse)"),
        ("Texte secondaire",  "#64748b  (gris bleu)"),
        ("Accent principal",  "#3b82f6  (bleu vif)"),
        ("Meilleure methode", "#22c55e  (vert)"),
        ("Valeur exacte",     "#60a5fa  (bleu clair)"),
        ("Police",            "Segoe UI, SF Pro Text (systeme)"),
    ]
    for i, r in enumerate(design):
        pdf.tr(list(r), [60, 130], alt=(i % 2 == 0))

    # ==========================================================================
    #  PAGE 8 -- Architecture
    # ==========================================================================
    pdf.add_page()

    pdf.ch("8", "Architecture Technique")

    pdf.sec("8.1  Architecture monolithique Flask")
    pdf.code(
        "  NAVIGATEUR WEB  (Frontend)\n"
        "  +----------------------------------------------------------+\n"
        "  |   HTML5 + CSS3 + JavaScript vanilla                       |\n"
        "  |   - Saisie de f(x), parametres, methodes                  |\n"
        "  |   - Appels fetch() vers l'API Flask                       |\n"
        "  |   - 4 graphiques Plotly.js interactifs                    |\n"
        "  |   - Rendu LaTeX via MathJax 3 (CDN)                       |\n"
        "  |   - Tableau comparatif + export CSV                        |\n"
        "  +------------------------------+----------------------------+\n"
        "                                 |  HTTP/JSON  (localhost:5000)\n"
        "                                 |  POST /api/integrate\n"
        "                                 |  POST /api/derive\n"
        "                                 |  POST /api/convergence\n"
        "                                 v\n"
        "  SERVEUR  Flask  (app.py)\n"
        "  +----------------------------------------------------------+\n"
        "  |   Flask 3.x  +  Python 3.13                               |\n"
        "  |   - Route GET /  -> rendu templates/index.html            |\n"
        "  |   - Route POST /api/integrate  -> integration.py          |\n"
        "  |   - Route POST /api/derive     -> derivation.py           |\n"
        "  |   - Route POST /api/convergence                           |\n"
        "  |   - _clean() : NaN/Inf -> None (serialisation JSON)       |\n"
        "  +----------------------------------------------------------+\n"
        "         |                |              |\n"
        "   [symbolic.py]   [integration.py]  [derivation.py]\n"
        "   SymPy parsing   6 methodes num.   4 methodes num.\n"
        "   LaTeX, exact    rectangle, trap.  forward, backward\n"
        "   derivative_expr simpson, gauss    central, order2"
    )

    pdf.sec("8.2  Structure des fichiers du projet")
    pdf.code(
        "PROJET_PERSO/\n"
        "+-- app.py                  <- Serveur Flask (routes + API REST)\n"
        "+-- templates/\n"
        "|   +-- index.html          <- Interface complete (HTML+CSS+JS)\n"
        "+-- backend/\n"
        "    +-- symbolic.py         <- SymPy : parse(), to_latex(), exact_*\n"
        "    +-- integration.py      <- 6 methodes : rectangle_gauche, trapeze...\n"
        "    +-- derivation.py       <- 4 methodes : forward, backward, central...\n"
        "    +-- schemas.py          <- Modeles Pydantic (garde pour validation)\n"
        "    +-- requirements.txt    <- Dependances Python\n"
        "+-- generate_cdc_v3.py      <- Ce generateur de PDF\n"
        "+-- CLAUDE.md               <- Instructions pour Claude Code"
    )

    pdf.sec("8.3  Flux de donnees -- Integration")
    pdf.th(["Etape", "Action", "Fichier/Composant"], [10, 115, 65])
    flux = [
        ("1", "Utilisateur saisit sin(x), a=0, b=pi, n=100",       "index.html"),
        ("2", "JS envoie POST /api/integrate avec JSON body",        "fetch() -> app.py"),
        ("3", "Flask parse la requete et appelle symbolic.parse()",  "app.py -> symbolic.py"),
        ("4", "SymPy calcule valeur exacte et LaTeX",                "symbolic.py"),
        ("5", "integ.run_all() applique les 6 methodes",             "integration.py"),
        ("6", "Erreurs calculees vs valeur exacte",                  "integration.py"),
        ("7", "Reponse JSON renvoyee : latex, exact, results, curve","app.py"),
        ("8", "JS met a jour formule MathJax, cartes, graphiques",   "index.html"),
        ("9", "Plotly.react() redessine les 4 graphiques",           "index.html (JS)"),
    ]
    for i, r in enumerate(flux):
        pdf.tr(list(r), [10, 115, 65], alt=(i % 2 == 0))

    # ==========================================================================
    #  PAGE 9 -- API REST
    # ==========================================================================
    pdf.add_page()

    pdf.ch("9", "Specification de l'API REST")

    pdf.sec("9.1  Vue d'ensemble des endpoints")
    pdf.th(["Methode", "Route", "Description"], [20, 50, 120])
    routes = [
        ("GET",  "/",                   "Rendu de l'interface HTML (templates/index.html)"),
        ("GET",  "/api/examples",       "Retourne la liste des fonctions exemples precharges"),
        ("POST", "/api/integrate",      "Calcul d'integration numerique avec N methodes"),
        ("POST", "/api/derive",         "Calcul de derivation numerique avec N methodes"),
        ("POST", "/api/convergence",    "Courbe d'erreur = f(n) pour toutes les methodes"),
    ]
    for i, r in enumerate(routes):
        pdf.tr(list(r), [20, 50, 120], alt=(i % 2 == 0))
    pdf.ln(3)

    pdf.sec("9.2  POST /api/integrate")
    pdf.set_font("Helvetica", "B", 9)
    pdf.cell(0, 5, "Corps de la requete (JSON) :", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(1)
    pdf.code(
        '{\n'
        '  "function" : "sin(x)",          // Expression Python valide\n'
        '  "a"        : 0,                 // Borne inferieure de l\'intervalle\n'
        '  "b"        : 3.14159265,        // Borne superieure  (b > a OBLIGATOIRE)\n'
        '  "n"        : 100,               // Subdivisions  2 <= n <= 10000\n'
        '  "methods"  : ["trapeze", "simpson", "gauss", "rectangle_gauche"]\n'
        '}'
    )
    pdf.set_font("Helvetica", "B", 9)
    pdf.cell(0, 5, "Reponse JSON (HTTP 200) :", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(1)
    pdf.code(
        '{\n'
        '  "latex"  : "\\\\sin{\\\\left(x \\\\right)}",\n'
        '  "exact"  : 2.0,\n'
        '  "results": {\n'
        '    "trapeze"          : {"value": 1.9998, "error_abs": 1.65e-4, "error_rel": 0.008,   "time_ms": 0.8},\n'
        '    "simpson"          : {"value": 2.0000, "error_abs": 3.4e-7,  "error_rel": 1.7e-5,  "time_ms": 0.5},\n'
        '    "gauss"            : {"value": 2.0000, "error_abs": 8.9e-15, "error_rel": 4.4e-13, "time_ms": 0.3},\n'
        '    "rectangle_gauche" : {"value": 1.9835, "error_abs": 0.0165,  "error_rel": 0.82,    "time_ms": 0.3}\n'
        '  },\n'
        '  "curve" : {"x": [0.0, 0.005, "..."], "y": [0.0, 0.005, "..."]},\n'
        '  "viz"   : {"type": "line", "x": [...], "y": [...]}\n'
        '}'
    )

    pdf.sec("9.3  POST /api/derive")
    pdf.code(
        'Requete :\n'
        '{\n'
        '  "function" : "x**3 + 2*x",\n'
        '  "x0"       : 2.0,\n'
        '  "h"        : 0.001,\n'
        '  "methods"  : ["forward", "backward", "central", "order2"]\n'
        '}\n\n'
        'Reponse :\n'
        '{\n'
        '  "latex"  : "x^{3} + 2 x",\n'
        '  "exact"  : 14.0,\n'
        '  "results": {\n'
        '    "forward"  : {"value": 14.006001, "error_abs": 6.0e-3, "time_ms": 0.1},\n'
        '    "backward" : {"value": 13.994001, "error_abs": 6.0e-3, "time_ms": 0.1},\n'
        '    "central"  : {"value": 14.000001, "error_abs": 1.0e-6, "time_ms": 0.1},\n'
        '    "order2"   : {"value":  6.0,      "error_abs": 8.0,    "time_ms": 0.1}\n'
        '  },\n'
        '  "curve"   : {"x": [...], "y": [...], "dy_exact": [...], "dy_num": [...]},\n'
        '  "tangent" : {"x": [0.6, 1.4], "y": [7.2, 19.2]},\n'
        '  "x0": 2.0, "y0": 12.0\n'
        '}'
    )

    # ==========================================================================
    #  PAGE 10 -- Contraintes + Risques
    # ==========================================================================
    pdf.add_page()

    pdf.ch("10", "Contraintes Non-Fonctionnelles")

    pdf.sec("10.1  Performance")
    pdf.th(["Indicateur", "Exigence", "Condition"], [55, 48, 87])
    perf = [
        ("Temps de reponse API",  "< 2 secondes",  "n <= 1000, machine standard"),
        ("Temps de reponse API",  "< 5 secondes",  "n <= 10000"),
        ("Chargement de la page", "< 3 secondes",  "Premiere ouverture"),
        ("Rendu graphiques",      "< 1 seconde",   "Apres reception JSON"),
    ]
    for i, r in enumerate(perf):
        pdf.tr(list(r), [55, 48, 87], alt=(i % 2 == 0))
    pdf.ln(3)

    pdf.sec("10.2  Compatibilite navigateurs")
    for it in [
        "Chrome 100+, Firefox 100+, Edge 100+ (support ES2020 requis)",
        "Pas de Node.js requis -- Plotly.js et MathJax charges via CDN",
        "Python 3.13 minimum (syntaxe type hints modernes)",
    ]:
        pdf.bullet(it)
    pdf.ln(2)

    pdf.sec("10.3  Securite")
    for it in [
        "Parsing SymPy dans un namespace controle (whitelist sin, cos, exp...) -- jamais eval()",
        "Aucune execution de code arbitraire cote serveur",
        "Valeur NaN/Inf nettoyee avant serialisation JSON (_clean())",
        "Pas de base de donnees, pas de session -- application stateless",
    ]:
        pdf.bullet(it)

    pdf.ch("11", "Gestion des Risques")
    pdf.th(["Risque identifie", "Impact", "Probabilite", "Mesure de mitigation"], [48, 20, 20, 102])
    risks = [
        ("Expression SymPy invalide (log(-1), sqrt(-1))", "Haut",  "Moyenne",
         "try/except sur sympify() + message d'erreur explicite"),
        ("Divergence numerique (overflow numpy)",          "Haut",  "Faible",
         "Capture des numpy warnings, retour None propre"),
        ("Intervalle invalide (a >= b)",                   "Moyen", "Haute",
         "Validation dans l'endpoint Flask avant calcul"),
        ("Gauss-Legendre trop lent (n > 500)",             "Moyen", "Faible",
         "Limite n <= 500 noeuds dans gauss()"),
        ("Port 5000 deja utilise",                         "Faible","Faible",
         "Message clair + tuer les processus Python existants"),
        ("CDN indisponible (Plotly, MathJax)",             "Moyen", "Tres faible",
         "L'API fonctionne ; seul l'affichage est degrade"),
    ]
    for i, r in enumerate(risks):
        pdf.risk_row(*r, alt=(i % 2 == 0))

    # ==========================================================================
    #  PAGE 11 -- Planning + Validation
    # ==========================================================================
    pdf.add_page()

    pdf.ch("12", "Planning de Realisation  (6 jours)")
    pdf.th(["Phase", "Taches", "Livrable", "Duree"], [18, 105, 46, 21])
    planning = [
        ("Ph. 1", "Installation Python 3.13, Flask, SymPy, SciPy, NumPy. Structure dossiers.",
         "Environnement OK",    "Jour 1"),
        ("Ph. 2", "backend/symbolic.py : parse, to_latex, exact_integral, exact_derivative.",
         "symbolic.py valide",  "Jour 2"),
        ("Ph. 3", "backend/integration.py : 6 methodes + run_all(). Tests Python.",
         "integration.py OK",   "Jour 2-3"),
        ("Ph. 4", "backend/derivation.py : 4 methodes + run_all(). app.py Flask + 4 routes.",
         "API fonctionnelle",   "Jour 3-4"),
        ("Ph. 5", "templates/index.html : sidebar, cartes metrics, 4 graphiques Plotly.",
         "Interface complete",  "Jour 5-6"),
        ("Ph. 6", "Tests end-to-end, corrections, export CSV, generation PDF cahier.",
         "Application finale",  "Jour 6"),
    ]
    for i, r in enumerate(planning):
        pdf.tr(list(r), [18, 105, 46, 21], alt=(i % 2 == 0))
    pdf.ln(5)

    pdf.ch("13", "Criteres de Validation et Tests")
    pdf.sec("13.1  Tests fonctionnels")
    pdf.th(["ID", "Description du test", "Resultat attendu"], [10, 105, 75])
    tests = [
        ("T1", "Saisir sin(x) -- verifier rendu LaTeX",             "sin(x) rendu en LaTeX correct"),
        ("T2", "Integrer sin(x) sur [0,pi] -- verifier valeur",     "Toutes methodes ~ 2.0"),
        ("T3", "Comparer les erreurs des 6 methodes",               "Gauss << Simpson << Trapezes << Rect."),
        ("T4", "Deriver x**3+2x en x=2 -- verifier",               "Central ~ 14.0, forward ~ 14.006"),
        ("T5", "Courbe convergence -- verifier decroissance",        "Pentes negatives log-log"),
        ("T6", "Saisir '1/x**' -- verifier gestion erreur",         "Message rouge 'Fonction invalide'"),
        ("T7", "Entrer a >= b -- verifier validation",              "Message 'b doit etre > a'"),
        ("T8", "Exporter CSV -- verifier fichier",                  "Fichier numintegra.csv telecharge"),
        ("T9", "Tester avec exp(-x**2) sur [-2, 2]",               "Valeur ~ 1.7725 (sqrt(pi))"),
    ]
    for i, r in enumerate(tests):
        pdf.tr(list(r), [10, 105, 75], alt=(i % 2 == 0))
    pdf.ln(3)

    pdf.sec("13.2  Tests de performance")
    for it in [
        "Temps reponse /api/integrate avec n=100 < 2 secondes (mesure navigateur DevTools)",
        "Temps reponse /api/integrate avec n=1000 < 5 secondes",
        "Rendu graphiques Plotly < 1 seconde apres reception JSON",
        "Pas d'erreur console JavaScript au chargement",
        "API retourne HTTP 200 pour toutes les requetes valides",
        "API retourne HTTP 400/500 avec message clair pour les requetes invalides",
    ]:
        pdf.bullet(it)

    # ==========================================================================
    #  PAGE 12 -- Technologies + Glossaire
    # ==========================================================================
    pdf.add_page()

    pdf.ch("14", "Technologies et Dependances")

    pdf.sec("14.1  Tableau des technologies")
    pdf.th(["Couche", "Technologie", "Version", "Role"], [28, 40, 20, 102])
    tech = [
        ("Serveur",    "Python",      "3.13",  "Langage principal du projet"),
        ("Serveur",    "Flask",       "3.x",   "Framework web leger (API REST + rendu HTML)"),
        ("Numerique",  "NumPy",       "1.26",  "Tableaux, linspace, leggauss, operations"),
        ("Numerique",  "SciPy",       "1.13",  "trapezoid(), simpson() optimises"),
        ("Symbolique", "SymPy",       "1.12",  "sympify, integrate, diff, latex"),
        ("Frontend",   "HTML5/CSS3",  "--",     "Interface utilisateur statique"),
        ("Frontend",   "JavaScript",  "ES2020","Logique UI, appels fetch(), gestion des donnees"),
        ("Graphiques", "Plotly.js",   "2.32",  "Graphiques scientifiques interactifs (CDN)"),
        ("Maths",      "MathJax",     "3.x",   "Rendu LaTeX dans le navigateur (CDN)"),
    ]
    for i, r in enumerate(tech):
        pdf.tr(list(r), [28, 40, 20, 102], alt=(i % 2 == 0))
    pdf.ln(3)

    pdf.sec("14.2  Installation et demarrage")
    pdf.code(
        "# Installation des dependances Python\n"
        "pip install flask sympy scipy numpy\n"
        "\n"
        "# Lancement de l'application\n"
        "py -3.13 app.py\n"
        "\n"
        "# Ouverture dans le navigateur\n"
        "http://localhost:5000\n"
        "\n"
        "# Aucun npm, aucun Node.js, aucun build requis."
    )

    pdf.ch("15", "Glossaire")
    pdf.th(["Terme", "Definition"], [50, 140])
    terms = [
        ("Integration numerique",
         "Approximation de l'integrale definie INT(a,b) f(x)dx par une somme finie."),
        ("Derivation numerique",
         "Approximation de la derivee f'(x0) par differences finies (forward, central)."),
        ("Differences finies",
         "Technique discretisant les derivees : f'(x) ~ [f(x+h)-f(x)]/h."),
        ("Ordre de convergence O(h^k)",
         "Vitesse de diminution de l'erreur : O(h2) => diviser h par 2 => erreur /4."),
        ("Pas h",
         "Espacement entre deux points d'evaluation. Petit h => precision accrue."),
        ("Subdivisions n",
         "Nombre de sous-intervalles de [a,b]. Plus n est grand, plus le resultat est precis."),
        ("SymPy",
         "Bibliotheque Python de calcul symbolique : integration exacte, derivee, LaTeX."),
        ("NumPy",
         "Tableaux numeriques et operations vectorisees tres rapides en Python."),
        ("SciPy",
         "Algorithmes scientifiques avances : simpson(), trapezoid(), etc."),
        ("Flask",
         "Framework web Python leger qui gere les routes HTTP et le rendu HTML."),
        ("API REST",
         "Architecture HTTP : le frontend envoie des requetes JSON, le serveur repond JSON."),
        ("Plotly.js",
         "Bibliotheque graphique JavaScript pour graphiques interactifs (zoom, export PNG)."),
        ("LaTeX",
         "Systeme de composition typographique pour les formules mathematiques."),
        ("MathJax",
         "Moteur JavaScript qui rend les formules LaTeX dans le navigateur web."),
    ]
    for i, (term, defn) in enumerate(terms):
        is_alt = (i % 2 == 0)
        pdf.set_fill_color(240, 246, 255) if is_alt else pdf.set_fill_color(*pdf.WHITE)
        pdf.set_font("Helvetica", "B", 8.5)
        pdf.set_text_color(*pdf.NAVY)
        pdf.cell(50, 6.5, f" {term}", fill=True, border=1)
        pdf.set_font("Helvetica", "", 8.5)
        pdf.set_text_color(*pdf.TEXT)
        pdf.multi_cell(140, 6.5, f" {defn}", fill=True, border=1)

    # -- Sortie ----------------------------------------------------------------
    out = r"c:\Users\HP\OneDrive\Bureau\MARIKO\PROJET_PERSO\Cahier_des_Charges_NumIntegra_v3.pdf"
    pdf.output(out)
    print(f"PDF genere : {out}")


if __name__ == "__main__":
    build()
