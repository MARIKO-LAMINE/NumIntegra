"""
Guide complet NumIntegra - Document PDF pedagogique
"""
from fpdf import FPDF


class Guide(FPDF):
    NAVY  = (15, 32, 64)
    BLUE  = (30, 100, 200)
    LBLUE = (220, 235, 255)
    WHITE = (255, 255, 255)
    TEXT  = (25, 25, 25)
    GRAY  = (110, 110, 110)
    GREEN = (22, 163, 74)
    RED   = (185, 28, 28)
    AMBER = (180, 100, 0)
    DARK  = (18, 26, 40)

    def header(self):
        self.set_fill_color(*self.NAVY)
        self.rect(0, 0, 210, 12, "F")
        self.set_fill_color(*self.BLUE)
        self.rect(0, 12, 210, 2, "F")
        self.set_font("Helvetica", "B", 8)
        self.set_text_color(*self.WHITE)
        self.set_xy(0, 1.5)
        self.cell(0, 9, "NumIntegra  |  Guide de Comprehension  |  MARIKO Lamine  |  2026", align="C")
        self.set_text_color(*self.TEXT)
        self.set_y(20)

    def footer(self):
        self.set_y(-12)
        self.set_fill_color(*self.NAVY)
        self.rect(0, self.get_y(), 210, 12, "F")
        self.set_font("Helvetica", "I", 7)
        self.set_text_color(*self.WHITE)
        self.cell(0, 12,
                  f"Page {self.page_no()}  |  NumIntegra -- Guide Pedagogique  |  Analyse Numerique 2026",
                  align="C")

    # ------------------------------------------------------------------ helpers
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

    def body(self, text):
        self.set_font("Helvetica", "", 9.5)
        self.set_text_color(*self.TEXT)
        self.multi_cell(0, 5.5, text)
        self.ln(1.5)

    def bullet(self, text, level=1):
        self.set_font("Helvetica", "", 9.5)
        self.set_text_color(*self.TEXT)
        indent = (level - 1) * 8
        self.set_x(self.l_margin + indent)
        self.cell(5, 5.8, "-")
        self.set_x(self.l_margin + indent + 5)
        self.multi_cell(0, 5.8, text)

    def formula_box(self, label, formula):
        self.set_fill_color(240, 246, 255)
        self.set_draw_color(*self.BLUE)
        self.set_line_width(0.6)
        self.set_font("Helvetica", "B", 9)
        self.set_text_color(*self.NAVY)
        self.cell(0, 6, f"  {label}", new_x="LMARGIN", new_y="NEXT",
                  fill=True, border="LTR")
        self.set_font("Courier", "B", 10)
        self.set_text_color(*self.BLUE)
        self.cell(0, 8, f"    {formula}", new_x="LMARGIN", new_y="NEXT",
                  fill=True, border="LBR")
        self.set_line_width(0.2)
        self.set_draw_color(0, 0, 0)
        self.set_text_color(*self.TEXT)
        self.ln(3)

    def info_box(self, text, color=None):
        c = color or self.BLUE
        self.set_fill_color(232, 242, 255)
        self.set_draw_color(*c)
        self.set_line_width(1.0)
        self.set_font("Helvetica", "I", 9)
        self.set_text_color(*self.NAVY)
        self.multi_cell(0, 5.8, f"   {text}", fill=True, border="L")
        self.set_line_width(0.2)
        self.set_draw_color(0, 0, 0)
        self.ln(2)

    def good_box(self, text):
        self.set_fill_color(220, 252, 231)
        self.set_draw_color(*self.GREEN)
        self.set_line_width(1.0)
        self.set_font("Helvetica", "B", 9)
        self.set_text_color(14, 100, 50)
        self.multi_cell(0, 5.8, f"   {text}", fill=True, border="L")
        self.set_line_width(0.2)
        self.set_draw_color(0, 0, 0)
        self.set_text_color(*self.TEXT)
        self.ln(2)

    def warn_box(self, text):
        self.set_fill_color(255, 247, 230)
        self.set_draw_color(*self.AMBER)
        self.set_line_width(1.0)
        self.set_font("Helvetica", "B", 9)
        self.set_text_color(120, 60, 0)
        self.multi_cell(0, 5.8, f"   {text}", fill=True, border="L")
        self.set_line_width(0.2)
        self.set_draw_color(0, 0, 0)
        self.set_text_color(*self.TEXT)
        self.ln(2)

    def code(self, text):
        self.set_fill_color(*self.DARK)
        self.set_text_color(180, 210, 245)
        self.set_font("Courier", "", 8)
        self.multi_cell(0, 4.8, text, fill=True)
        self.set_text_color(*self.TEXT)
        self.ln(2)

    def th(self, cols, widths):
        self.set_fill_color(*self.NAVY)
        self.set_text_color(*self.WHITE)
        self.set_font("Helvetica", "B", 9)
        for c, w in zip(cols, widths):
            self.cell(w, 7.5, f" {c}", fill=True, border=1, align="C")
        self.ln()
        self.set_text_color(*self.TEXT)

    def tr(self, cells, widths, alt=False, bold_first=False):
        self.set_fill_color(240, 246, 255) if alt else self.set_fill_color(*self.WHITE)
        for i, (cell, w) in enumerate(zip(cells, widths)):
            f = "B" if (bold_first and i == 0) else ""
            self.set_font("Helvetica", f, 9)
            self.set_text_color(*self.NAVY if (bold_first and i == 0) else self.TEXT)
            self.cell(w, 6.5, f" {cell}", fill=True, border=1)
        self.ln()
        self.set_text_color(*self.TEXT)

    def btn_box(self, color_rgb, label, description):
        # Simulated button
        self.set_fill_color(*color_rgb)
        self.set_text_color(*self.WHITE)
        self.set_font("Helvetica", "B", 9)
        self.cell(55, 9, f"  {label}", fill=True, align="L")
        self.set_font("Helvetica", "", 9)
        self.set_fill_color(248, 250, 255)
        self.set_text_color(*self.TEXT)
        self.cell(0, 9, f"  {description}", fill=True, border="RTB",
                  new_x="LMARGIN", new_y="NEXT")
        self.ln(1)


# =============================================================================
def build():
    pdf = Guide()
    pdf.set_auto_page_break(auto=True, margin=18)
    pdf.set_margins(15, 20, 15)

    # =========================================================================
    #  PAGE DE COUVERTURE
    # =========================================================================
    pdf.add_page()
    pdf.set_fill_color(*pdf.NAVY)
    pdf.rect(0, 0, 210, 297, "F")
    pdf.set_fill_color(20, 60, 140)
    pdf.rect(0, 0, 210, 155, "F")
    pdf.set_fill_color(*pdf.BLUE)
    pdf.rect(0, 153, 210, 4, "F")

    pdf.set_fill_color(*pdf.WHITE)
    pdf.rect(15, 88, 180, 140, "F")

    pdf.set_xy(15, 94)
    pdf.set_font("Helvetica", "B", 36)
    pdf.set_text_color(*pdf.NAVY)
    pdf.cell(180, 16, "NumIntegra", align="C", new_x="LMARGIN", new_y="NEXT")

    pdf.set_x(15)
    pdf.set_font("Helvetica", "", 12)
    pdf.set_text_color(*pdf.BLUE)
    pdf.cell(180, 8, "Guide Complet de Comprehension du Projet",
             align="C", new_x="LMARGIN", new_y="NEXT")

    pdf.set_fill_color(*pdf.BLUE)
    pdf.rect(35, pdf.get_y() + 5, 140, 1.5, "F")
    pdf.ln(14)

    pdf.set_x(15)
    pdf.set_font("Helvetica", "B", 13)
    pdf.set_text_color(*pdf.NAVY)
    pdf.cell(180, 9,
             "COMPRENDRE LE PROJET, LES MATHS ET L'INTERFACE",
             align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(5)

    pdf.set_x(15)
    pdf.set_font("Helvetica", "B", 10.5)
    pdf.set_text_color(*pdf.BLUE)
    pdf.cell(180, 7, "Etudiant : MARIKO Lamine", align="C",
             new_x="LMARGIN", new_y="NEXT")
    pdf.set_x(15)
    pdf.set_font("Helvetica", "", 9)
    pdf.set_text_color(100, 110, 140)
    pdf.cell(180, 6, "Cours d'Analyse Numerique  |  Annee 2026",
             align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(10)

    # Badges
    badges = [
        ("Explication",   (30, 100, 200)),
        ("Mathematiques", (155, 89, 182)),
        ("Interface UI",  (39, 120, 60)),
        ("Code Python",   (180, 80, 0)),
    ]
    x0 = 18
    for name, col in badges:
        pdf.set_fill_color(*col)
        pdf.set_text_color(*pdf.WHITE)
        pdf.set_font("Helvetica", "B", 8)
        pdf.set_x(x0)
        pdf.cell(38, 8, name, fill=True, align="C")
        x0 += 41

    pdf.set_y(260)
    pdf.set_x(15)
    pdf.set_font("Helvetica", "", 8)
    pdf.set_text_color(160, 190, 240)
    pdf.cell(180, 6,
             "Ce document explique le projet NumIntegra de A a Z pour comprendre et presenter",
             align="C")
    pdf.set_y(268)
    pdf.set_x(15)
    pdf.cell(180, 6,
             "Lancement :  py -3.13 app.py   ->   http://localhost:5000",
             align="C")

    # =========================================================================
    #  TABLE DES MATIERES
    # =========================================================================
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 14)
    pdf.set_text_color(*pdf.NAVY)
    pdf.cell(0, 10, "TABLE DES MATIERES", align="C",
             new_x="LMARGIN", new_y="NEXT")
    pdf.set_fill_color(*pdf.BLUE)
    pdf.rect(15, pdf.get_y(), 180, 1.5, "F")
    pdf.ln(7)

    toc = [
        ("1.",  "C'est quoi ce projet ?",                       "3"),
        ("2.",  "L'idee derriere : l'Analyse Numerique",        "3"),
        ("3.",  "Comment fonctionne l'application (schema)",    "4"),
        ("4.",  "Explication de chaque bouton de l'interface",  "5"),
        ("5.",  "Les 4 methodes de Derivation Numerique",       "7"),
        ("6.",  "Les 7 methodes d'Integration Numerique",       "9"),
        ("7.",  "Ce qui s'affiche apres avoir clique Calculer", "11"),
        ("8.",  "Les fichiers du projet expliques",             "12"),
        ("9.",  "Pour ton oral : questions et reponses",        "13"),
    ]
    for num, title, page in toc:
        pdf.set_font("Helvetica", "B", 9.5)
        pdf.set_text_color(*pdf.NAVY)
        pdf.cell(13, 7.5, num)
        pdf.set_font("Helvetica", "", 9.5)
        pdf.set_text_color(*pdf.TEXT)
        w_t = pdf.get_string_width(title)
        pdf.cell(w_t + 2, 7.5, title)
        dots_w = 163 - 13 - w_t - 2 - 10
        pdf.set_text_color(*pdf.GRAY)
        pdf.cell(dots_w, 7.5, "." * int(dots_w / 1.9))
        pdf.set_font("Helvetica", "B", 9.5)
        pdf.set_text_color(*pdf.BLUE)
        pdf.cell(10, 7.5, page, align="R", new_x="LMARGIN", new_y="NEXT")

    # =========================================================================
    #  PAGE 3 -- C'est quoi + Analyse numerique
    # =========================================================================
    pdf.add_page()

    pdf.ch("1", "C'est quoi ce projet ?")
    pdf.body(
        "NumIntegra est une application web d'analyse numerique. Tu lui donnes une fonction "
        "mathematique (par exemple sin(x)), et elle te calcule soit son INTEGRALE (l'aire "
        "sous la courbe), soit sa DERIVEE (la pente en un point), en utilisant plusieurs "
        "methodes numeriques. Elle compare ensuite les resultats et te dit laquelle est "
        "la plus precise."
    )

    pdf.info_box(
        "En resume : NumIntegra = calculatrice scientifique web qui compare plusieurs "
        "methodes de calcul numerique et affiche leurs erreurs par rapport a la valeur exacte."
    )
    pdf.ln(2)

    pdf.sec("Le probleme que resout NumIntegra")
    pdf.body(
        "En mathematiques, calculer une integrale ou une derivee exactement (analytiquement) "
        "n'est pas toujours possible ou pratique. L'analyse numerique propose des methodes "
        "pour APPROCHER ces valeurs avec un ordinateur, en faisant beaucoup de petits calculs "
        "simples. NumIntegra montre combien chaque methode est precise et comment l'erreur "
        "diminue quand on augmente le nombre de points de calcul."
    )

    pdf.sec("Exemple concret : integrale de sin(x) entre 0 et pi")
    pdf.th(["Methode", "Valeur calculee", "Valeur exacte", "Erreur absolue"], [55, 40, 40, 45])
    ex = [
        ("Rectangle gauche (n=100)", "1.9835427", "2.0000000", "0.0164573"),
        ("Trapezes (n=100)",          "1.9998355", "2.0000000", "0.0001645"),
        ("Simpson 1/3 (n=100)",       "1.9999999", "2.0000000", "0.0000001"),
        ("Gauss-Legendre (n=100)",     "2.0000000", "2.0000000", "0.0000000000001"),
    ]
    for i, r in enumerate(ex):
        pdf.tr(list(r), [55, 40, 40, 45], alt=(i % 2 == 0), bold_first=True)
    pdf.info_box(
        "La methode de Gauss-Legendre est 1 milliard de fois plus precise que les rectangles. "
        "C'est ca l'interet de comparer les methodes !"
    )

    pdf.ch("2", "L'idee derriere : l'Analyse Numerique")

    pdf.sec("2.1  Qu'est-ce qu'une integrale ?")
    pdf.body(
        "L'integrale de f(x) entre a et b represente l'AIRE sous la courbe de f entre "
        "les deux bornes a et b. Si f(x) = sin(x), a=0, b=pi, l'aire exacte = 2.0\n\n"
        "Le probleme : comment un ordinateur calcule-t-il cette aire ? Il ne peut pas "
        "faire du calcul symbolique directement. Il approche l'aire en la decoupant en "
        "petites formes simples (rectangles, trapezes...) dont il additionne les surfaces."
    )
    pdf.code(
        "  Idee des rectangles :              Idee des trapezes :\n"
        "  \n"
        "  f(x) |  ___                        f(x) |  /\\\n"
        "       | |   |___                         | /  \\\n"
        "       | |   |   |___                     |/    \\_\n"
        "       +-+---+---+---+---> x              +---------> x\n"
        "         a                 b\n"
        "  \n"
        "  Aire ~= h*(f(x0)+f(x1)+f(x2)+...)   Aire ~= h/2*(f(x0)+2*f(x1)+...+f(xn))"
    )

    pdf.sec("2.2  Qu'est-ce qu'une derivee ?")
    pdf.body(
        "La derivee f'(x0) represente la PENTE de la courbe au point x0. "
        "C'est la vitesse de variation de f en ce point. "
        "Geometriquement, c'est la pente de la tangente a la courbe en x0.\n\n"
        "Un ordinateur approche cette pente en regardant comment f change "
        "entre deux points tres proches espaces d'un pas h."
    )
    pdf.formula_box(
        "Derivee exacte de sin(x) en x0=1 :",
        "f'(1) = cos(1) = 0.54030230586814"
    )
    pdf.formula_box(
        "Approximation numerique Forward (h=0.001) :",
        "f'(1) ~ [sin(1.001) - sin(1)] / 0.001 = 0.54072295  (erreur : 4.2e-4)"
    )
    pdf.formula_box(
        "Approximation numerique Centrale (h=0.001) :",
        "f'(1) ~ [sin(1.001) - sin(0.999)] / 0.002 = 0.54030222  (erreur : 9e-8)"
    )

    # =========================================================================
    #  PAGE 4 -- Schema de fonctionnement
    # =========================================================================
    pdf.add_page()

    pdf.ch("3", "Comment fonctionne l'application (schema)")

    pdf.sec("3.1  Vue d'ensemble : 3 couches")
    pdf.code(
        "+================================================================+\n"
        "|          CE QUE TU VOIS (Navigateur web)                       |\n"
        "|                                                                |\n"
        "|   - L'interface HTML : boutons, champs, tableaux               |\n"
        "|   - Plotly.js : dessine les 4 graphiques interactifs           |\n"
        "|   - MathJax  : affiche les formules en beau LaTeX              |\n"
        "|   - JavaScript : gere les clics, envoie les calculs au serveur |\n"
        "+===========================+====================================+\n"
        "                            |\n"
        "      Tu cliques [Calculer] |\n"
        "      Le JS envoie :        |   POST /api/derive\n"
        "      {function:'sin(x)',   |   {x0:1.0, h:0.001,\n"
        "       x0:1.0, h:0.001,     |    methods:['forward','central']}\n"
        "       methods:[...]}       |\n"
        "                            v\n"
        "+================================================================+\n"
        "|          SERVEUR PYTHON (app.py -- Flask)                      |\n"
        "|                                                                |\n"
        "|   app.py recoit la requete HTTP                                |\n"
        "|        |                                                       |\n"
        "|        +-- symbolic.py  : SymPy parse sin(x)                  |\n"
        "|        |                  calcule valeur EXACTE = cos(1)      |\n"
        "|        |                  genere LaTeX pour l'affichage       |\n"
        "|        |                                                       |\n"
        "|        +-- derivation.py : applique Forward et Central        |\n"
        "|                            calcule les erreurs                |\n"
        "|                                                                |\n"
        "|   app.py renvoie un JSON avec :                                |\n"
        "|   {latex, exact:0.5403, results:{forward:{...}, central:{...}}}|\n"
        "+================================================================+\n"
        "                            |\n"
        "                            v\n"
        "+================================================================+\n"
        "|   Le navigateur recoit le JSON et affiche :                    |\n"
        "|   - La formule LaTeX via MathJax                               |\n"
        "|   - Les cartes metriques (valeur + erreur par methode)         |\n"
        "|   - 4 graphiques Plotly interactifs                            |\n"
        "|   - Le tableau comparatif                                      |\n"
        "+================================================================+"
    )

    pdf.sec("3.2  Les fichiers Python qui font les calculs")
    pdf.th(["Fichier", "Role", "Contenu principal"], [40, 55, 85])
    files = [
        ("app.py",         "Serveur Flask",         "4 routes API : /, /api/integrate, /api/derive, /api/convergence"),
        ("symbolic.py",    "Calcul exact (SymPy)",  "parse() : valide f(x) | exact_integral() | exact_derivative() | to_latex()"),
        ("integration.py", "6 methodes integration","rectangle_gauche, trapeze, simpson, simpson38, milieu, gauss + run_all()"),
        ("derivation.py",  "4 methodes derivation", "forward, backward, central, order2 + run_all()"),
        ("index.html",     "Interface complete",    "HTML + CSS + JavaScript + appels fetch() + graphiques Plotly"),
    ]
    for i, r in enumerate(files):
        pdf.tr(list(r), [40, 55, 85], alt=(i % 2 == 0), bold_first=True)

    pdf.ln(3)
    pdf.sec("3.3  Lancement en une commande")
    pdf.code(
        "# Dans le terminal, depuis le dossier PROJET_PERSO :\n"
        "py -3.13 app.py\n"
        "\n"
        "# Tu verras :\n"
        " * Running on http://127.0.0.1:5000\n"
        "\n"
        "# Puis ouvre dans ton navigateur :\n"
        "http://localhost:5000"
    )
    pdf.good_box(
        "Pas besoin de npm, pas de Node.js, pas de build. Une seule commande suffit."
    )

    # =========================================================================
    #  PAGE 5-6 -- Explication boutons
    # =========================================================================
    pdf.add_page()

    pdf.ch("4", "Explication de chaque bouton de l'interface")

    pdf.info_box(
        "L'image montree est en MODE DERIVATION (bouton bleu a droite). "
        "On explique ici chaque element visible de haut en bas."
    )
    pdf.ln(2)

    # BOUTON 1 : Mode toggle
    pdf.sec("BOUTON 1 & 2  --  Le toggle Mode de Calcul")
    pdf.code(
        " +---------------------------+---------------------------+\n"
        " |    INT Integration        |  d/dx  Derivation  (bleu)|\n"
        " +---------------------------+---------------------------+"
    )
    pdf.body(
        "C'est un interrupteur entre les deux modes de l'application.\n"
        "Un seul peut etre actif a la fois (fond bleu = actif)."
    )
    pdf.th(["Bouton", "Mode actif", "Parametres affiches", "Ce qu'on calcule"], [28, 28, 60, 64])
    pdf.tr(["INT Integration", "Fond sombre", "Bornes a, b + Slider n",
            "Aire sous f(x) entre a et b"], [28, 28, 60, 64])
    pdf.tr(["d/dx Derivation",  "Fond BLEU",  "Point x0 + Pas h",
            "Pente de f(x) au point x0"], [28, 28, 60, 64], alt=True)
    pdf.ln(3)
    pdf.warn_box(
        "Sur l'image, DERIVATION est bleu = actif. C'est pourquoi on voit x0 et h "
        "au lieu de a, b, n."
    )

    pdf.ln(2)
    pdf.sec("CHAMP  --  f(x) = sin(x)")
    pdf.body(
        "C'est la fonction mathematique a etudier. Tu tapes en syntaxe Python."
    )
    pdf.th(["Ce que tu tapes", "Signification mathematique"], [60, 120])
    fns = [
        ("sin(x)",       "sinus de x"),
        ("cos(x)",       "cosinus de x"),
        ("x**2",         "x au carre (x^2)"),
        ("x**3 - x",     "x cube moins x"),
        ("exp(-x**2)",   "e puissance (-x^2)  -- courbe en cloche"),
        ("1/(1+x**2)",   "1 divise par (1+x^2)"),
        ("sqrt(1-x**2)", "racine carree de (1-x^2)  -- demi-cercle"),
        ("log(x)",       "logarithme naturel de x"),
    ]
    for i, r in enumerate(fns):
        pdf.tr(list(r), [60, 120], alt=(i % 2 == 0), bold_first=True)
    pdf.ln(2)
    pdf.warn_box("IMPORTANT : en Python x^2 s'ecrit x**2 (deux etoiles), pas x^2 !")

    pdf.ln(2)
    pdf.sec("LISTE DEROULANTE  --  Exemples rapides")
    pdf.body(
        "Un menu avec des fonctions precharges. En cliquant sur un exemple, "
        "le champ f(x) ET les parametres (a, b ou x0) se remplissent automatiquement. "
        "Tres utile pour tester sans taper a la main."
    )

    # =========================================================================
    #  Parametres specifiques
    # =========================================================================
    pdf.add_page()

    pdf.sec("CHAMP  --  Point x0 = 1.0  (mode Derivation uniquement)")
    pdf.code(
        "  Point x0\n"
        "  +----------+\n"
        "  |  1.0     |\n"
        "  +----------+"
    )
    pdf.body(
        "x0 est le point PRECIS ou on veut calculer la derivee de f.\n\n"
        "Exemple : pour f(x) = sin(x) avec x0 = 1.0, on cherche f'(1.0) = cos(1) = 0.5403\n"
        "Si tu mets x0 = 0, tu cherches f'(0) = cos(0) = 1.0\n"
        "Si tu mets x0 = pi/2 ~ 1.5708, tu cherches f'(pi/2) = cos(pi/2) = 0.0"
    )
    pdf.info_box(
        "Geometriquement : x0 est l'endroit ou on trace la tangente a la courbe. "
        "La derivee est la pente de cette tangente."
    )

    pdf.ln(2)
    pdf.sec("CHAMP  --  Pas h = 0.001  (mode Derivation uniquement)")
    pdf.code(
        "  Pas h\n"
        "  +----------+\n"
        "  |  0.001   |\n"
        "  +----------+"
    )
    pdf.body(
        "h est la distance entre les points utilises pour approcher la derivee.\n"
        "La formule Forward utilise f(x0) et f(x0+h). Si h=0.001, on evalue "
        "la fonction en x0=1.0 et en x0+h=1.001."
    )
    pdf.th(["Valeur de h", "Avantage", "Inconvenient"], [35, 85, 60])
    hs = [
        ("h = 0.1",        "Calcul rapide, resultats stables",   "Erreur importante (~1%)"),
        ("h = 0.001",      "Bon compromis precision/stabilite",  "Erreur ~1e-6 (tres bien)"),
        ("h = 0.000001",   "Tres precis en theorie",             "Erreurs arrondis ordinateur"),
        ("h = 0.00000001", "Inutile",                            "Erreur numerique domine"),
    ]
    for i, r in enumerate(hs):
        pdf.tr(list(r), [35, 85, 60], alt=(i % 2 == 0), bold_first=True)
    pdf.good_box("Valeur recommandee : h = 0.001 ou h = 0.0001. C'est le meilleur compromis.")

    pdf.ln(2)
    pdf.sec("PARAMETRE  --  n  (mode Integration uniquement)")
    pdf.code(
        "  +------+\n"
        "  | 100  |    <-- champ numerique\n"
        "  +------+\n"
        "  |======o--------------|   <-- slider (2 a 1000)\n"
        "  Subdivisions n = 100"
    )
    pdf.body(
        "n est le NOMBRE DE MORCEAUX en lesquels on decoupe l'intervalle [a, b] "
        "pour approcher l'integrale.\n\n"
        "Si a=0, b=1, n=4 : on divise [0,1] en 4 sous-intervalles de largeur h=0.25 :\n"
        "   [0, 0.25], [0.25, 0.5], [0.5, 0.75], [0.75, 1.0]\n\n"
        "En general : h = (b - a) / n  (largeur de chaque sous-intervalle)\n"
        "Plus n est grand (beaucoup de morceaux) => h est petit => erreur est petite."
    )
    pdf.th(["Methode", "Doublement de n => erreur", "Formule erreur"], [40, 65, 75])
    n_rows = [
        ("Rectangle gauche/droit", "divisee par 2",  "O(h)   : h = (b-a)/n"),
        ("Trapezes + Milieu",      "divisee par 4",  "O(h^2) : h^2 = (b-a)^2/n^2"),
        ("Simpson 1/3 et 3/8",     "divisee par 16", "O(h^4) : h^4 = (b-a)^4/n^4"),
        ("Gauss-Legendre",         "divisee expo.",  "O(h^{2n}) : convergence exponentielle"),
    ]
    for i, r in enumerate(n_rows):
        pdf.tr(list(r), [40, 65, 75], alt=(i % 2 == 0), bold_first=True)
    pdf.info_box(
        "Exemple concret : Simpson 1/3, sin(x) sur [0,pi]\n"
        "  n=10  : erreur = 3.3e-8\n"
        "  n=20  : erreur = 2.1e-9  (divise par 16, confirme O(h^4))\n"
        "  n=100 : erreur = 1.1e-13\n"
        "Contrainte Simpson 1/3 : n DOIT etre pair. Simpson 3/8 : n multiple de 3."
    )
    pdf.good_box("Valeur recommandee : n=100 pour un bon equilibre vitesse/precision.")
    pdf.ln(2)

    pdf.sec("BOUTON PRINCIPAL  --  Calculer")
    pdf.code(
        "  +========================================+\n"
        "  |   (eclair)  Calculer                   |\n"
        "  +========================================+"
    )
    pdf.body(
        "C'est le bouton principal. Quand tu cliques, voici ce qui se passe en detail :"
    )
    pdf.th(["Etape", "Action", "Qui le fait"], [8, 110, 62])
    steps = [
        ("1", "Le JS lit : f(x)=sin(x), x0=1.0, h=0.001, methodes=[forward,central]", "Navigateur"),
        ("2", "Envoie POST /api/derive au serveur Flask avec ces donnees en JSON",     "JavaScript"),
        ("3", "Flask recoit la requete et appelle symbolic.parse('sin(x)')",           "app.py"),
        ("4", "SymPy valide la fonction et calcule la valeur EXACTE cos(1)=0.5403",   "symbolic.py"),
        ("5", "forward() calcule [sin(1.001)-sin(1)]/0.001 = 0.54072",                "derivation.py"),
        ("6", "central() calcule [sin(1.001)-sin(0.999)]/0.002 = 0.54030",            "derivation.py"),
        ("7", "Flask renvoie JSON : {latex, exact, results, curve, tangent}",         "app.py"),
        ("8", "JS affiche les cartes, formule LaTeX, graphiques Plotly, tableau",     "Navigateur"),
    ]
    for i, r in enumerate(steps):
        pdf.tr(list(r), [8, 110, 62], alt=(i % 2 == 0))

    # =========================================================================
    #  PAGE 7-8 -- Les 4 methodes de derivation
    # =========================================================================
    pdf.add_page()

    pdf.ch("5", "Les 4 methodes de Derivation Numerique")

    pdf.info_box(
        "Toutes ces methodes approximent la meme chose : f'(x0), la pente de f en x0. "
        "Elles different par leur formule et leur precision."
    )
    pdf.ln(2)

    # FORWARD
    pdf.sec("METHODE 1  --  Forward  O(h)  [puce rouge]")
    pdf.body(
        "Aussi appelee 'difference progressive'. On regarde comment f change "
        "en allant vers la DROITE de x0."
    )
    pdf.formula_box("Formule", "f'(x0) ~= [f(x0 + h) - f(x0)] / h")
    pdf.body("Explication : la pente = variation / distance = [hauteur a droite - hauteur actuelle] / h")
    pdf.code(
        "  Pour sin(x), x0=1.0, h=0.001 :\n"
        "  f(1.001) = sin(1.001) = 0.841770...\n"
        "  f(1.000) = sin(1.000) = 0.841471...\n"
        "  Forward  = (0.841770 - 0.841471) / 0.001 = 0.54072...\n"
        "  Exacte   = cos(1.0)                      = 0.54030...\n"
        "  Erreur   = |0.54072 - 0.54030|           = 0.00042  (4.2e-4)"
    )
    pdf.warn_box(
        "O(h) signifie : si on divise h par 10, l'erreur est divisee par 10. "
        "Ce n'est pas tres bon."
    )
    pdf.ln(2)

    # BACKWARD
    pdf.sec("METHODE 2  --  Backward  O(h)  [puce orange]")
    pdf.body(
        "Aussi appelee 'difference retrograde'. On regarde vers la GAUCHE de x0."
    )
    pdf.formula_box("Formule", "f'(x0) ~= [f(x0) - f(x0 - h)] / h")
    pdf.code(
        "  Pour sin(x), x0=1.0, h=0.001 :\n"
        "  f(1.000) = 0.841471...\n"
        "  f(0.999) = sin(0.999) = 0.841172...\n"
        "  Backward = (0.841471 - 0.841172) / 0.001 = 0.53988...\n"
        "  Exacte   = 0.54030...\n"
        "  Erreur   = 0.00042  (symetrique a Forward)"
    )
    pdf.info_box(
        "Remarque : Forward donne 0.54072 (trop grand), Backward donne 0.53988 (trop petit). "
        "La vraie valeur 0.54030 est ENTRE les deux. C'est pourquoi la methode Central, "
        "qui fait la moyenne des deux directions, est beaucoup plus precise."
    )
    pdf.ln(2)

    # CENTRAL
    pdf.sec("METHODE 3  --  Central  O(h2)  [puce verte]  -- LA MEILLEURE")
    pdf.body(
        "Aussi appelee 'difference centree'. On regarde des DEUX cotes a la fois."
    )
    pdf.formula_box("Formule", "f'(x0) ~= [f(x0 + h) - f(x0 - h)] / (2*h)")
    pdf.body(
        "Pourquoi c'est meilleur ? Les erreurs de Forward et Backward se COMPENSENT. "
        "Mathematiquement, le developpement de Taylor montre que les termes d'erreur "
        "en h s'annulent, et il reste seulement des termes en h^2."
    )
    pdf.code(
        "  Pour sin(x), x0=1.0, h=0.001 :\n"
        "  f(1.001) = 0.841770...\n"
        "  f(0.999) = 0.841172...\n"
        "  Central  = (0.841770 - 0.841172) / (2*0.001) = 0.54030222...\n"
        "  Exacte   = 0.54030230...\n"
        "  Erreur   = 0.0000000087  (8.7e-9)  !!!"
    )
    pdf.good_box(
        "O(h2) signifie : si on divise h par 10, l'erreur est divisee par 100. "
        "Central est environ 50 000 fois plus precis que Forward avec les memes parametres !"
    )

    pdf.add_page()

    # DERIVEE 2DE
    pdf.sec("METHODE 4  --  Derivee seconde  O(h2)  [puce violette]")
    pdf.body(
        "ATTENTION : c'est different des 3 premieres methodes. Ceci calcule la "
        "DERIVEE SECONDE f''(x0), pas la derivee premiere.\n\n"
        "La derivee seconde mesure la COURBURE de la courbe en x0 :\n"
        "- f''(x0) > 0 : la courbe est convexe (tournee vers le haut)\n"
        "- f''(x0) < 0 : la courbe est concave (tournee vers le bas)\n"
        "- f''(x0) = 0 : point d'inflexion"
    )
    pdf.formula_box("Formule", "f''(x0) ~= [f(x0+h) - 2*f(x0) + f(x0-h)] / h^2")
    pdf.code(
        "  Pour sin(x), x0=1.0, h=0.001 :\n"
        "  f(1.001) = 0.841770...\n"
        "  f(1.000) = 0.841471...\n"
        "  f(0.999) = 0.841172...\n"
        "  Derivee 2de = (0.841770 - 2*0.841471 + 0.841172) / (0.001)^2\n"
        "              = -0.841471...\n"
        "  Exacte = -sin(1) = -0.841471...\n"
        "  Erreur ~ 1e-7"
    )
    pdf.info_box(
        "Pour sin(x), la derivee seconde est -sin(x). En x0=1, f''(1) = -sin(1) = -0.8415. "
        "Ca confirme que la courbe sin(x) est concave (en forme de colline) en x=1."
    )

    pdf.ln(3)
    pdf.sec("Resume comparatif des 4 methodes de derivation")
    pdf.th(["Methode", "Formule simplifiee", "Ordre", "Erreur typique (h=0.001)"],
           [35, 80, 18, 57])
    methods_der = [
        ("Forward",       "[f(x+h) - f(x)] / h",          "O(h)",  "~ 4e-4"),
        ("Backward",      "[f(x) - f(x-h)] / h",          "O(h)",  "~ 4e-4"),
        ("Central",       "[f(x+h) - f(x-h)] / (2h)",     "O(h2)", "~ 9e-8  <- MEILLEUR"),
        ("Derivee 2de",   "[f(x+h)-2f(x)+f(x-h)] / h2",  "O(h2)", "~ 1e-7  (2nd ordre)"),
    ]
    for i, r in enumerate(methods_der):
        pdf.tr(list(r), [35, 80, 18, 57], alt=(i % 2 == 0), bold_first=True)

    # =========================================================================
    #  PAGE 9-10 -- Les 6 methodes d'integration
    # =========================================================================
    pdf.add_page()

    pdf.ch("6", "Les 7 methodes d'Integration Numerique")

    pdf.info_box(
        "Ces methodes calculent toutes la meme chose : l'aire sous f(x) entre a et b. "
        "Elles different par la forme geometrique utilisee pour decoupe cette aire."
    )
    pdf.ln(2)

    pdf.sec("METHODE 1  --  Rectangle gauche  O(h)")
    pdf.body(
        "On divise [a,b] en n rectangles egaux. La hauteur de chaque rectangle = "
        "f au bord GAUCHE de l'intervalle."
    )
    pdf.formula_box("Formule", "I ~= h * [f(x0) + f(x1) + f(x2) + ... + f(x_{n-1})]")
    pdf.formula_box("h =", "(b-a)/n  (largeur de chaque rectangle)")
    pdf.warn_box("Imprecis pour les fonctions qui varient beaucoup. Ordre O(h) = lent a converger.")
    pdf.ln(2)

    pdf.sec("METHODE 2  --  Rectangle droit  O(h)")
    pdf.body(
        "On divise [a,b] en n rectangles egaux. La hauteur de chaque rectangle = "
        "f au bord DROIT de l'intervalle (au lieu du bord gauche)."
    )
    pdf.formula_box("Formule", "I ~= h * [f(x1) + f(x2) + f(x3) + ... + f(xn)]")
    pdf.formula_box("h =", "(b-a)/n  avec xi = a + i*h  (i = 1 a n)")
    pdf.body(
        "Difference avec Rectangle gauche :\n"
        "  - Rectangle gauche utilise f(x0), f(x1), ..., f(x_{n-1})  (bords gauches)\n"
        "  - Rectangle droit  utilise f(x1), f(x2), ..., f(xn)       (bords droits)\n\n"
        "Les deux ont le meme ordre de convergence O(h), mais des erreurs de signe oppose :\n"
        "  - Si f est croissante : gauche sous-estime, droit surestime\n"
        "  - Si f est decroissante : gauche surestime, droit sous-estime\n"
        "La MOYENNE des deux donne exactement la methode des Trapezes (ordre O(h2))."
    )
    pdf.warn_box("Meme precision que Rectangle gauche. Les deux servent surtout a illustrer "
                 "le concept de base ; preferer Trapezes ou Simpson en pratique.")
    pdf.ln(2)

    pdf.sec("METHODE 4  --  Trapezes  O(h2)")
    pdf.body(
        "Au lieu de rectangles, on utilise des TRAPEZES (formes a 4 cotes dont 2 paralleles). "
        "C'est comme joindre les points de la courbe par des segments droits."
    )
    pdf.formula_box("Formule", "I ~= h/2 * [f(x0) + 2*f(x1) + 2*f(x2) + ... + 2*f(x_{n-1}) + f(xn)]")
    pdf.good_box("O(h2) : doublement de n => erreur divisee par 4. Bien meilleur que les rectangles.")
    pdf.ln(2)

    pdf.sec("METHODE 5  --  Simpson 1/3  O(h4)")
    pdf.body(
        "Au lieu de lignes droites, Simpson approche la courbe par des PARABOLES "
        "(courbes du 2eme degre) sur chaque paire de sous-intervalles. "
        "Contrainte : n doit etre pair."
    )
    pdf.formula_box("Formule", "I ~= h/3 * [f(x0) + 4*f(x1) + 2*f(x2) + 4*f(x3) + ... + f(xn)]")
    pdf.formula_box("Coefficients", "Toujours : 1, 4, 2, 4, 2, ..., 4, 1")
    pdf.good_box("O(h4) : doublement de n => erreur divisee par 16 ! Tres efficace.")
    pdf.ln(2)

    pdf.sec("METHODE 6  --  Simpson 3/8  O(h4)")
    pdf.body(
        "Variante de Simpson qui travaille sur des groupes de 3 sous-intervalles "
        "au lieu de 2. Contrainte : n doit etre multiple de 3."
    )
    pdf.formula_box("Formule", "I ~= 3h/8 * [f(x0) + 3*f(x1) + 3*f(x2) + 2*f(x3) + ... + f(xn)]")
    pdf.ln(2)

    pdf.sec("METHODE 3  --  Point milieu  O(h2)")
    pdf.body(
        "Comme les rectangles, mais la hauteur est prise au MILIEU de chaque "
        "sous-intervalle (pas au bord gauche ou droit). Surprenamment, c'est "
        "plus precis que les trapezes avec le meme nombre de points !"
    )
    pdf.formula_box("Formule", "I ~= h * [f(x0+h/2) + f(x1+h/2) + ... + f(x_{n-1}+h/2)]")
    pdf.ln(2)

    pdf.add_page()

    pdf.sec("METHODE 7  --  Gauss-Legendre  O(h^{2n})  -- LA PLUS PRECISE")
    pdf.body(
        "C'est la methode la plus sophistiquee. Au lieu de prendre des points "
        "egalement espaces, elle choisit des points OPTIMAUX (les zeros du "
        "polynome de Legendre) et leur attribue des poids optimaux.\n\n"
        "Resultat : avec seulement n points, elle est exacte pour tous les "
        "polynomes de degre <= 2n-1. Et pour les fonctions regulieres comme "
        "sin(x) ou exp(x), la convergence est EXPONENTIELLE."
    )
    pdf.formula_box("Formule", "I ~= (b-a)/2 * SUM(wi * f(xi))  avec xi = zeros de P_n sur [-1,1]")
    pdf.code(
        "  Exemple : sin(x) sur [0, pi] :\n"
        "  n=5   points Gauss : erreur = 1.0e-10\n"
        "  n=10  points Gauss : erreur = 2.0e-16   (limite machine !)\n"
        "  n=100 rectangles   : erreur = 1.6e-4\n"
        "\n"
        "  Gauss avec 10 points = rectangles avec 1 million de points !"
    )
    pdf.good_box(
        "Gauss-Legendre est la methode recommandee pour les fonctions regulieres. "
        "C'est pour ca qu'elle est presque toujours la meilleure dans le tableau comparatif."
    )
    pdf.ln(3)

    pdf.sec("Resume comparatif des 7 methodes d'integration")
    pdf.th(["Methode", "Forme geometrique", "Ordre", "n double => erreur..."],
           [42, 62, 22, 64])
    methods_int = [
        ("Rectangle gauche",  "Rectangles (bord gauche)",  "O(h)",   "divisee par 2"),
        ("Rectangle droit",   "Rectangles (bord droit)",   "O(h)",   "divisee par 2"),
        ("Point milieu",       "Rectangles (bord centre)",  "O(h2)",  "divisee par 4"),
        ("Trapezes",           "Trapezes",                  "O(h2)",  "divisee par 4"),
        ("Simpson 1/3",        "Paraboles (par paires)",    "O(h4)",  "divisee par 16"),
        ("Simpson 3/8",        "Paraboles (par triplets)",  "O(h4)",  "divisee par 16"),
        ("Gauss-Legendre",     "Noeuds et poids optimaux",  "O(h^2n)","divisee exponentiellement"),
    ]
    for i, r in enumerate(methods_int):
        pdf.tr(list(r), [42, 62, 22, 64], alt=(i % 2 == 0), bold_first=True)

    # =========================================================================
    #  PAGE 11 -- Ce qui s'affiche apres Calculer
    # =========================================================================
    pdf.add_page()

    pdf.ch("7", "Ce qui s'affiche apres avoir clique Calculer")

    pdf.sec("7.1  La banniere de formule")
    pdf.body(
        "En haut des resultats, MathJax affiche la formule en LaTeX. "
        "Par exemple sin(x) s'affiche comme une belle formule typographiee."
    )

    pdf.sec("7.2  Les cartes metriques")
    pdf.body(
        "Une carte par methode selectionnee + une carte pour la valeur exacte. "
        "Chaque carte montre : le nom de la methode, la valeur calculee, l'erreur absolue. "
        "La meilleure methode (erreur minimale) a une bordure verte et un badge 'meilleure'."
    )
    pdf.code(
        "  +------------------+  +------------------+  +------------------+\n"
        "  | TRAPEZES         |  | SIMPSON 1/3  [v] |  | EXACTE (SymPy)   |\n"
        "  | 1.99983550       |  | 2.00000001       |  | 2.0000000000     |\n"
        "  | err = 1.64e-4    |  | err = 1.08e-8    |  | valeur analytique|\n"
        "  +------------------+  +--[bordure verte]--+  +--[bordure bleue]--+"
    )

    pdf.sec("7.3  Les 4 graphiques Plotly (interactifs)")
    pdf.info_box(
        "Tous les graphiques sont interactifs : zoom, survol pour voir les valeurs, "
        "clic sur la legende pour masquer/afficher une courbe, telechargement en PNG."
    )
    pdf.ln(2)

    pdf.set_fill_color(20, 50, 120)
    pdf.set_text_color(*pdf.WHITE)
    pdf.set_font("Helvetica", "B", 9.5)
    pdf.cell(0, 7, "  GRAPHIQUE 1 -- Courbe de f(x)",
             fill=True, new_x="LMARGIN", new_y="NEXT")
    pdf.ln(1)
    pdf.set_text_color(*pdf.TEXT)
    pdf.body(
        "Ce graphique affiche la fonction f(x) que tu as saisie, tracee en bleu.\n\n"
        "EN MODE INTEGRATION :\n"
        "  - La courbe f(x) est tracee entre les bornes a et b\n"
        "  - L'aire sous la courbe est coloree en bleu translucide\n"
        "  - Deux lignes pointillees jaunes marquent les bornes a et b\n"
        "  - Visuellement, c'est CETTE aire que toutes les methodes essaient de calculer\n\n"
        "EN MODE DERIVATION :\n"
        "  - La courbe f(x) est tracee autour du point x0\n"
        "  - Un point jaune marque la position (x0, f(x0)) sur la courbe\n"
        "  - Une ligne rose en tirets represente la TANGENTE a la courbe en x0\n"
        "  - La pente de cette tangente = f'(x0) = ce qu'on cherche a calculer\n"
        "  - Plus la tangente est inclinee, plus la derivee est grande en valeur absolue"
    )
    pdf.info_box(
        "Pourquoi c'est utile : ce graphique te donne l'intuition geometrique. "
        "Avant de regarder les chiffres, tu vois si la fonction est positive, croissante, "
        "si elle a des pics, et ou se situe x0 sur la courbe."
    )
    pdf.ln(3)

    pdf.set_fill_color(20, 100, 50)
    pdf.set_text_color(*pdf.WHITE)
    pdf.set_font("Helvetica", "B", 9.5)
    pdf.cell(0, 7, "  GRAPHIQUE 2 -- Approximation numerique",
             fill=True, new_x="LMARGIN", new_y="NEXT")
    pdf.ln(1)
    pdf.set_text_color(*pdf.TEXT)
    pdf.body(
        "Ce graphique montre COMMENT la premiere methode selectionnee approxime le calcul.\n\n"
        "EN MODE INTEGRATION (selon la methode) :\n"
        "  - Rectangles gauche/droit/milieu : barres colorees empilees sous f(x), "
        "tu vois directement comment les rectangles approximent l'aire reelle\n"
        "  - Trapezes : noeuds marques sur la courbe, segments droits entre les points, "
        "aire coloree entre les segments et l'axe x\n"
        "  - Simpson / Gauss : noeuds d'evaluation marques sur la courbe\n"
        "  Intuition : si les barres collent bien a la courbe => bonne approximation\n\n"
        "EN MODE DERIVATION :\n"
        "  - Courbe jaune = f'(x) EXACTE calculee par SymPy sur tout l'intervalle\n"
        "  - Courbe verte pointillee = f'(x) NUMERIQUE par differences centrales\n"
        "  - Si les deux courbes se superposent parfaitement : h est bien choisi\n"
        "  - Si elles divergent : h est trop grand (erreur de troncature)"
    )
    pdf.info_box(
        "Pourquoi c'est utile : tu vois visuellement la QUALITE de l'approximation. "
        "Avec n=4 rectangles, tu vois les 'escaliers' qui ratent la courbe. "
        "Avec n=100, les rectangles sont si fins qu'ils collent a la courbe."
    )
    pdf.ln(3)

    pdf.set_fill_color(160, 20, 90)
    pdf.set_text_color(*pdf.WHITE)
    pdf.set_font("Helvetica", "B", 9.5)
    pdf.cell(0, 7, "  GRAPHIQUE 3 -- Convergence log-log  (Integration seulement)",
             fill=True, new_x="LMARGIN", new_y="NEXT")
    pdf.ln(1)
    pdf.set_text_color(*pdf.TEXT)
    pdf.body(
        "Ce graphique est UNIQUEMENT disponible en mode Integration. "
        "Il montre comment l'erreur absolue evolue quand n augmente "
        "(de n=2 jusqu'a n=2048, en puissances de 2).\n\n"
        "Les deux axes sont en ECHELLE LOGARITHMIQUE :\n"
        "  - Axe X : log(n)  -- nombre de subdivisions\n"
        "  - Axe Y : log(erreur absolue)\n\n"
        "COMMENT LIRE LE GRAPHIQUE :\n"
        "  - Une droite de pente -1 = methode O(h)   : Rectangles\n"
        "  - Une droite de pente -2 = methode O(h^2) : Trapezes, Milieu\n"
        "  - Une droite de pente -4 = methode O(h^4) : Simpson 1/3 et 3/8\n"
        "  - Gauss descend bien plus vite (presque vertical) : convergence exponentielle\n\n"
        "Plus la courbe descend vite vers le bas, plus la methode est efficace."
    )
    pdf.code(
        "  Exemple : sin(x) sur [0, pi]\n"
        "\n"
        "  log(erreur)\n"
        "      0 |  *  (Rectangles)\n"
        "     -2 |    *  *\n"
        "     -4 |        *  *  (Trapezes)\n"
        "     -6 |              *  *\n"
        "     -8 |                    *  (Simpson)\n"
        "    -10 |                          * *\n"
        "    -14 |                                  * (Gauss, chute rapide)\n"
        "        +--+--+--+--+--+--+--+--+--+--> log(n)\n"
        "           2  4  8 16 32 64 128 256"
    )
    pdf.good_box(
        "Ce graphique est le coeur pedagogique de l'application : il rend VISIBLE "
        "et MESURABLE la difference d'efficacite entre les methodes numeriques."
    )
    pdf.ln(3)

    pdf.set_fill_color(140, 80, 0)
    pdf.set_text_color(*pdf.WHITE)
    pdf.set_font("Helvetica", "B", 9.5)
    pdf.cell(0, 7, "  GRAPHIQUE 4 -- Comparaison des erreurs absolues",
             fill=True, new_x="LMARGIN", new_y="NEXT")
    pdf.ln(1)
    pdf.set_text_color(*pdf.TEXT)
    pdf.body(
        "Graphique en barres verticales avec l'axe Y en echelle logarithmique. "
        "Chaque barre represente l'erreur absolue d'une methode POUR LES PARAMETRES ACTUELS.\n\n"
        "COMMENT LIRE :\n"
        "  - Barre COURTE = petite erreur = methode PRECISE\n"
        "  - Barre HAUTE  = grande erreur = methode IMPRECISE\n"
        "  - Les couleurs correspondent aux methodes (meme code couleur que les puces)\n"
        "  - La valeur exacte est affichee au-dessus de chaque barre\n\n"
        "Exemple typique avec sin(x) sur [0,pi], n=100 :\n"
        "  Rectangle gauche : 1.6e-2  (barre haute)\n"
        "  Trapezes          : 1.6e-4  (barre moyenne)\n"
        "  Simpson 1/3       : 1.1e-11 (barre tres courte)\n"
        "  Gauss-Legendre    : 2.2e-16 (barre quasi invisible)"
    )
    pdf.info_box(
        "Pourquoi l'echelle log ? Parce que les erreurs varient sur 14 ordres de grandeur "
        "(de 1e-2 a 1e-16). Sur une echelle lineaire, Simpson et Gauss seraient invisibles "
        "car leurs barres seraient millions de fois plus petites."
    )
    pdf.set_text_color(*pdf.TEXT)

    pdf.sec("7.4  Le tableau comparatif et l'export CSV")
    pdf.body(
        "Un tableau liste toutes les methodes avec : valeur numerique, erreur absolue, "
        "erreur relative (%), temps de calcul en ms. La meilleure methode est mise en "
        "evidence en vert. Un bouton 'Exporter CSV' permet de telecharger les resultats "
        "dans un fichier tableur."
    )

    # =========================================================================
    #  PAGE 12 -- Les fichiers
    # =========================================================================
    pdf.add_page()

    pdf.ch("8", "Les fichiers du projet expliques")

    pdf.sec("8.1  app.py -- Le chef d'orchestre")
    pdf.body(
        "C'est le fichier principal. Il fait deux choses :\n"
        "1. Il sert l'interface HTML quand tu ouvres http://localhost:5000\n"
        "2. Il expose une API REST pour recevoir les demandes de calcul et renvoyer les resultats"
    )
    pdf.code(
        "# app.py (simplifie)\n"
        "from flask import Flask, request, jsonify, render_template\n"
        "import symbolic, integration, derivation\n"
        "\n"
        "app = Flask(__name__)\n"
        "\n"
        "@app.route('/')                    # quand tu ouvres localhost:5000\n"
        "def index():\n"
        "    return render_template('index.html')  # envoie la page HTML\n"
        "\n"
        "@app.route('/api/derive', methods=['POST'])  # quand tu cliques Calculer\n"
        "def api_derive():\n"
        "    data = request.json            # recoit {function, x0, h, methods}\n"
        "    expr = symbolic.parse(data['function'])  # parse sin(x)\n"
        "    exact = symbolic.exact_derivative(expr, data['x0'])  # SymPy exact\n"
        "    results = derivation.run_all(f, x0, h, methods, exact)  # calcule\n"
        "    return jsonify(results)        # renvoie JSON au navigateur"
    )

    pdf.sec("8.2  symbolic.py -- Le calculateur exact (SymPy)")
    pdf.body(
        "Ce fichier utilise SymPy pour faire du calcul SYMBOLIQUE (pas numerique). "
        "Il calcule la vraie valeur mathematique, sans erreur d'arrondi."
    )
    pdf.th(["Fonction", "Ce qu'elle fait"], [55, 125])
    sympy_fns = [
        ("parse('sin(x)')",        "Convertit le texte en expression mathematique SymPy"),
        ("to_latex(expr)",         "Convertit en code LaTeX pour l'affichage : '\\sin{(x)}'"),
        ("to_numpy_func(expr)",    "Cree une fonction Python rapide (lambdify) pour les calculs"),
        ("exact_integral(expr,a,b)","Calcule INT(a,b) f(x)dx exactement avec SymPy"),
        ("exact_derivative(expr,x)","Calcule f'(x0) exactement avec SymPy diff()"),
    ]
    for i, r in enumerate(sympy_fns):
        pdf.tr(list(r), [55, 125], alt=(i % 2 == 0), bold_first=True)

    pdf.ln(2)
    pdf.sec("8.3  integration.py -- Les 6 methodes numeriques d'integration")
    pdf.body(
        "Chaque methode est une fonction Python independante qui prend en entree "
        "(f, a, b, n, exact) et renvoie (value, error_abs, error_rel, time_ms). "
        "La fonction run_all() appelle toutes les methodes selectionnees."
    )

    pdf.ln(2)
    pdf.sec("8.4  derivation.py -- Les 4 methodes numeriques de derivation")
    pdf.body(
        "Meme structure qu'integration.py. Chaque methode prend (f, x0, h, exact) "
        "et renvoie (value, error_abs, time_ms). La fonction run_all() les appelle toutes."
    )

    pdf.ln(2)
    pdf.sec("8.5  templates/index.html -- Toute l'interface")
    pdf.body(
        "Fichier unique de ~650 lignes contenant l'HTML, le CSS et le JavaScript. "
        "Il se charge via GET / et tourne dans ton navigateur. Il communique avec "
        "le serveur Flask via fetch() en JavaScript."
    )

    # =========================================================================
    #  PAGE 13 -- Pour l'oral
    # =========================================================================
    pdf.add_page()

    pdf.ch("9", "Pour ton oral : questions et reponses")

    pdf.info_box(
        "Cette section te prepare a repondre aux questions de ton enseignant "
        "sur le projet NumIntegra."
    )
    pdf.ln(2)

    questions = [
        (
            "Q1 : C'est quoi NumIntegra en une phrase ?",
            "NumIntegra est une application web interactive qui calcule et compare "
            "des integrales et des derivees numeriques en utilisant les bibliotheques "
            "Python NumPy, SciPy et SymPy, avec une interface graphique Plotly.js."
        ),
        (
            "Q2 : Pourquoi utiliser des methodes numeriques et pas juste SymPy ?",
            "SymPy calcule exactement mais certaines fonctions n'ont pas de primitive "
            "analytique (ex: exp(-x^2)). Les methodes numeriques fonctionnent pour "
            "toute fonction evaluable numeriquement, meme sans formule exacte."
        ),
        (
            "Q3 : Quelle est la difference entre Forward et Central ?",
            "Forward utilise f(x+h) et f(x) -- il regarde vers la droite uniquement. "
            "Central utilise f(x+h) et f(x-h) -- il regarde des deux cotes. "
            "Les erreurs de signe opposees se compensent dans Central, donnant une "
            "precision O(h2) au lieu de O(h) : 100 fois meilleur avec h=0.001."
        ),
        (
            "Q4 : Pourquoi Gauss-Legendre est-il si precis ?",
            "Il choisit des points et poids OPTIMAUX (zeros du polynome de Legendre) "
            "au lieu de points regulierement espaces. Cela lui permet d'etre exact "
            "pour les polynomes de degre <= 2n-1 et de converger exponentiellement "
            "pour les fonctions regulieres."
        ),
        (
            "Q5 : C'est quoi O(h2) ?",
            "C'est l'ordre de convergence. O(h2) signifie que l'erreur est proportionnelle "
            "a h^2. Si on divise h par 2 (ou double n), l'erreur est divisee par 4. "
            "O(h4) signifie que doubler n divise l'erreur par 16."
        ),
        (
            "Q6 : Pourquoi utiliser Flask et pas React/FastAPI comme prevu au debut ?",
            "Flask est plus simple : une seule commande (py -3.13 app.py), pas besoin "
            "de Node.js ni npm. Pour un projet academique, la simplicite prime. "
            "Flask sert a la fois l'HTML et l'API REST."
        ),
        (
            "Q7 : Comment l'application evite les injections de code malveillant ?",
            "SymPy utilise sympify() avec un namespace controle : seules les fonctions "
            "mathematiques (sin, cos, exp...) sont autorisees. La fonction Python eval() "
            "n'est jamais utilisee directement."
        ),
        (
            "Q8 : A quoi sert le graphique de convergence ?",
            "Il montre comment l'erreur diminue quand on augmente n. Sur une echelle "
            "log-log, une droite de pente -2 correspond a O(h2), une pente -4 a O(h4). "
            "Gauss a une pente beaucoup plus abrupte (convergence exponentielle)."
        ),
    ]

    for q_text, a_text in questions:
        pdf.set_fill_color(15, 32, 64)
        pdf.set_text_color(*pdf.WHITE)
        pdf.set_font("Helvetica", "B", 9)
        pdf.cell(0, 7, f"  {q_text}", fill=True,
                 new_x="LMARGIN", new_y="NEXT")
        pdf.set_fill_color(240, 246, 255)
        pdf.set_text_color(*pdf.TEXT)
        pdf.set_font("Helvetica", "", 9)
        pdf.multi_cell(0, 5.5, f"  => {a_text}", fill=True, border="LBR")
        pdf.ln(3)

    # =========================================================================
    #  ANNEXE A -- Fiches derivation
    # =========================================================================
    pdf.add_page()

    pdf.set_fill_color(10, 20, 50)
    pdf.set_text_color(*pdf.WHITE)
    pdf.set_font("Helvetica", "B", 12)
    pdf.cell(0, 10, "   ANNEXE A  --  Fiches de Reference : Derivation Numerique",
             fill=True, new_x="LMARGIN", new_y="NEXT")
    pdf.ln(4)

    pdf.info_box(
        "Pour chaque methode : formule complete, origine (developpement de Taylor), "
        "erreur dominante, exemple numerique, conseils d'utilisation."
    )
    pdf.ln(3)

    # ---- FORWARD ----
    pdf.set_fill_color(185, 28, 28)
    pdf.set_text_color(*pdf.WHITE)
    pdf.set_font("Helvetica", "B", 10)
    pdf.cell(0, 7, "  METHODE 1 : FORWARD (Difference progressive)  -- Ordre O(h)",
             fill=True, new_x="LMARGIN", new_y="NEXT")
    pdf.ln(2)
    pdf.set_text_color(*pdf.TEXT)

    pdf.body(
        "IDEE : approcher la derivee en regardant uniquement vers la DROITE de x0. "
        "C'est la traduction directe de la definition :  f'(x0) = lim(h->0) [f(x0+h)-f(x0)]/h"
    )
    pdf.formula_box("Formule", "f'(x0) = [f(x0 + h) - f(x0)] / h  +  O(h)")
    pdf.body(
        "ORIGINE (Taylor) : on ecrit le developpement de Taylor de f(x0+h) :\n"
        "   f(x0+h) = f(x0) + h*f'(x0) + (h^2/2)*f''(x0) + ...\n"
        "=> f'(x0) = [f(x0+h) - f(x0)] / h  -  (h/2)*f''(x0)  - ...\n"
        "Le terme dominant de l'erreur est  -(h/2)*f''(x0),  d'ou O(h)."
    )
    pdf.formula_box(
        "Erreur de troncature",
        "E_forward = -(h/2) * f''(x0)  +  O(h^2)"
    )
    pdf.code(
        "  Exemple : f(x)=sin(x), x0=1, h=0.001\n"
        "  f(1.001) = 0.84177120...\n"
        "  f(1.000) = 0.84147098...\n"
        "  Forward  = (0.84177120 - 0.84147098) / 0.001 = 0.54072...\n"
        "  Exacte   = cos(1)                            = 0.54030...\n"
        "  Erreur   = 4.2e-4   (= h/2 * |-sin(1)| = 0.001/2 * 0.841 = 4.2e-4  OK !)"
    )
    pdf.th(["h", "Erreur Forward", "Erreur Central", "Ratio (amelioration)"], [25, 50, 50, 55])
    hrows = [
        ("0.1",    "4.2e-2",   "4.2e-4",   "100x"),
        ("0.01",   "4.2e-3",   "4.2e-6",   "1000x"),
        ("0.001",  "4.2e-4",   "4.2e-8",   "10000x"),
        ("0.0001", "4.2e-5",   "4.2e-10",  "100000x"),
    ]
    for i, r in enumerate(hrows):
        pdf.tr(list(r), [25, 50, 50, 55], alt=(i % 2 == 0), bold_first=True)
    pdf.warn_box("A utiliser quand on ne dispose que des valeurs a droite de x0.")
    pdf.ln(3)

    # ---- BACKWARD ----
    pdf.set_fill_color(180, 60, 0)
    pdf.set_text_color(*pdf.WHITE)
    pdf.set_font("Helvetica", "B", 10)
    pdf.cell(0, 7, "  METHODE 2 : BACKWARD (Difference retrograde)  -- Ordre O(h)",
             fill=True, new_x="LMARGIN", new_y="NEXT")
    pdf.ln(2)
    pdf.set_text_color(*pdf.TEXT)

    pdf.body(
        "IDEE : symetrique de Forward. On regarde vers la GAUCHE de x0. "
        "Utile aux bords droits d'un domaine ou f(x0+h) n'est pas disponible."
    )
    pdf.formula_box("Formule", "f'(x0) = [f(x0) - f(x0 - h)] / h  +  O(h)")
    pdf.body(
        "ORIGINE (Taylor) : on ecrit f(x0-h) :\n"
        "   f(x0-h) = f(x0) - h*f'(x0) + (h^2/2)*f''(x0) - ...\n"
        "=> f'(x0) = [f(x0) - f(x0-h)] / h  +  (h/2)*f''(x0)  + ...\n"
        "Erreur dominante : +(h/2)*f''(x0).  Meme ordre que Forward, signe oppose !\n"
        "C'est precisement pourquoi la moyenne (Central) annule cet effet."
    )
    pdf.formula_box(
        "Erreur de troncature",
        "E_backward = +(h/2) * f''(x0)  +  O(h^2)"
    )
    pdf.good_box(
        "Observation cle : E_forward + E_backward = 0  (pour les termes en h). "
        "La moyenne des deux donne Central avec erreur en O(h^2)."
    )
    pdf.ln(3)

    pdf.add_page()

    # ---- CENTRAL ----
    pdf.set_fill_color(20, 100, 40)
    pdf.set_text_color(*pdf.WHITE)
    pdf.set_font("Helvetica", "B", 10)
    pdf.cell(0, 7, "  METHODE 3 : CENTRAL (Difference centree)  -- Ordre O(h^2)  [RECOMMANDEE]",
             fill=True, new_x="LMARGIN", new_y="NEXT")
    pdf.ln(2)
    pdf.set_text_color(*pdf.TEXT)

    pdf.body(
        "IDEE : faire la moyenne de Forward et Backward. Les erreurs en O(h) se "
        "compensent exactement, laissant une erreur residuelle en O(h^2)."
    )
    pdf.formula_box("Formule", "f'(x0) = [f(x0 + h) - f(x0 - h)] / (2h)  +  O(h^2)")
    pdf.body(
        "DEMONSTRATION (Taylor) :\n"
        "   f(x0+h) = f(x0) + h*f'  + (h^2/2)*f''  + (h^3/6)*f'''  + ...\n"
        "   f(x0-h) = f(x0) - h*f'  + (h^2/2)*f''  - (h^3/6)*f'''  + ...\n"
        "   Soustraction : f(x0+h) - f(x0-h) = 2h*f'  +  (h^3/3)*f'''  + ...\n"
        "   Division par 2h : f'(x0) = [f(x0+h)-f(x0-h)]/(2h)  -  (h^2/6)*f'''  + ...\n"
        "L'erreur dominante est -(h^2/6)*f'''(x0),  donc ORDRE O(h^2) !"
    )
    pdf.formula_box(
        "Erreur de troncature",
        "E_central = -(h^2/6) * f'''(x0)  +  O(h^4)"
    )
    pdf.code(
        "  Exemple : f(x)=sin(x), x0=1, h=0.001\n"
        "  f(1.001) = 0.841771...\n"
        "  f(0.999) = 0.841172...\n"
        "  Central  = (0.841771 - 0.841172) / 0.002 = 0.540302224...\n"
        "  Exacte   = cos(1)                        = 0.540302305...\n"
        "  Erreur   = 8.7e-9   (vs 4.2e-4 pour Forward : 50 000 fois mieux !)"
    )
    pdf.good_box(
        "MEILLEUR CHOIX par defaut. 2 evaluations de f, precision O(h^2). "
        "Seule limite : necessite f(x0-h), donc x0 ne doit pas etre un bord gauche."
    )
    pdf.ln(3)

    # ---- ORDRE 2 ----
    pdf.set_fill_color(90, 50, 160)
    pdf.set_text_color(*pdf.WHITE)
    pdf.set_font("Helvetica", "B", 10)
    pdf.cell(0, 7, "  METHODE 4 : ORDRE 2 (3 points, orientee avant)  -- Ordre O(h^2)",
             fill=True, new_x="LMARGIN", new_y="NEXT")
    pdf.ln(2)
    pdf.set_text_color(*pdf.TEXT)

    pdf.body(
        "IDEE : obtenir la precision O(h^2) sans utiliser f(x0-h). "
        "On utilise trois points vers la droite : x0, x0+h et x0+2h."
    )
    pdf.formula_box("Formule", "f'(x0) = [-3*f(x0) + 4*f(x0+h) - f(x0+2h)] / (2h)  +  O(h^2)")
    pdf.body(
        "ORIGINE : on ecrit les developpements de Taylor de f(x0+h) et f(x0+2h), "
        "puis on trouve la combinaison lineaire qui annule le terme en h.\n"
        "   f(x0+h)  = f + h*f' + (h^2/2)*f'' + (h^3/6)*f''' + ...\n"
        "   f(x0+2h) = f + 2h*f' + 2h^2*f'' + (4h^3/3)*f''' + ...\n"
        "   4*f(x0+h) - f(x0+2h) = 3*f + 2h*f'  + O(h^3)\n"
        "=> f'(x0) = [-3f(x0) + 4f(x0+h) - f(x0+2h)] / (2h)  + O(h^2)"
    )
    pdf.formula_box(
        "Erreur de troncature",
        "E_ordre2 = +(h^2/3) * f'''(x0)  +  O(h^3)"
    )
    pdf.info_box(
        "Cas d'utilisation : bord gauche d'un domaine ou x0-h n'existe pas "
        "(ex. derivee en t=0 dans un probleme temporel). Aussi utile quand le "
        "pas h est fixe et qu'on ne peut pas evaluer f en arriere."
    )
    pdf.ln(3)

    pdf.sec("Synthese derivation -- Comparaison directe")
    pdf.th(["Methode", "Formule", "Err. dominante", "h=0.001 => erreur", "Quand l'utiliser"],
           [25, 60, 42, 28, 35])
    comp_der = [
        ("Forward",  "[f(x+h)-f(x)]/h",         "h/2 * f''",    "~4e-4",  "Bord droit"),
        ("Backward", "[f(x)-f(x-h)]/h",          "h/2 * f''",    "~4e-4",  "Bord gauche"),
        ("Central",  "[f(x+h)-f(x-h)]/(2h)",     "h^2/6 * f'''", "~9e-9",  "Usage general"),
        ("Ordre 2",  "[-3f+4f(x+h)-f(x+2h)]/(2h)","h^2/3 * f'''","~3e-7",  "Bord gauche, O(h2)"),
    ]
    for i, r in enumerate(comp_der):
        pdf.tr(list(r), [25, 60, 42, 28, 35], alt=(i % 2 == 0), bold_first=True)

    # =========================================================================
    #  ANNEXE B -- Fiches integration
    # =========================================================================
    pdf.add_page()

    pdf.set_fill_color(10, 20, 50)
    pdf.set_text_color(*pdf.WHITE)
    pdf.set_font("Helvetica", "B", 12)
    pdf.cell(0, 10, "   ANNEXE B  --  Fiches de Reference : Integration Numerique",
             fill=True, new_x="LMARGIN", new_y="NEXT")
    pdf.ln(4)

    pdf.info_box(
        "Pour chaque methode : idee geometrique, formule complete, ordre de convergence, "
        "erreur dominante, contraintes sur n, quand l'utiliser."
    )
    pdf.ln(2)

    # ---- RECTANGLE GAUCHE ----
    pdf.set_fill_color(185, 28, 28)
    pdf.set_text_color(*pdf.WHITE)
    pdf.set_font("Helvetica", "B", 10)
    pdf.cell(0, 7, "  METHODE 1 : RECTANGLES GAUCHES  -- Ordre O(h)",
             fill=True, new_x="LMARGIN", new_y="NEXT")
    pdf.ln(2)
    pdf.set_text_color(*pdf.TEXT)

    pdf.body("GEOMETRIE : decoupage en n rectangles de largeur h = (b-a)/n. "
             "La hauteur de chaque rectangle = f(xi) au bord GAUCHE.")
    pdf.code(
        "  f(x) |   _       _\n"
        "       |  | |     | |\n"
        "       |  | |  _  | |\n"
        "       |  | | | | | |\n"
        "       +--+-+-+-+-+-+---> x\n"
        "          x0 x1 x2 x3\n"
        "  Largeur h identique pour chaque rectangle"
    )
    pdf.formula_box("Formule", "I = h * SUM(i=0 to n-1) f(xi)   ou  xi = a + i*h")
    pdf.formula_box("Erreur",  "E = -(b-a)*h/2 * f'(c)  pour un c dans [a,b]   -- O(h)")
    pdf.body("Contrainte : aucune. Fonctionne pour tout n >= 1.")
    pdf.warn_box("Sous-estime si f croissante, surestime si f decroissante. Peu precis.")
    pdf.ln(2)

    # ---- RECTANGLE DROIT ----
    pdf.set_fill_color(160, 60, 0)
    pdf.set_text_color(*pdf.WHITE)
    pdf.set_font("Helvetica", "B", 10)
    pdf.cell(0, 7, "  METHODE 2 : RECTANGLES DROITS  -- Ordre O(h)",
             fill=True, new_x="LMARGIN", new_y="NEXT")
    pdf.ln(2)
    pdf.set_text_color(*pdf.TEXT)
    pdf.formula_box("Formule", "I = h * SUM(i=1 to n) f(xi)   ou  xi = a + i*h")
    pdf.formula_box("Erreur",  "E = +(b-a)*h/2 * f'(c)   -- O(h)  (signe oppose aux gauches)")
    pdf.body("Contrainte : aucune. Meme ordre que Rectangle gauche mais erreur de signe oppose.")
    pdf.info_box("Astuce : faire la moyenne Rectangle gauche + Rectangle droit donne une "
                 "approximation d'ordre O(h^2) -- c'est exactement la methode des Trapezes !")
    pdf.ln(2)

    # ---- POINT MILIEU ----
    pdf.set_fill_color(150, 80, 0)
    pdf.set_text_color(*pdf.WHITE)
    pdf.set_font("Helvetica", "B", 10)
    pdf.cell(0, 7, "  METHODE 3 : POINT MILIEU (Rectangle centre)  -- Ordre O(h^2)",
             fill=True, new_x="LMARGIN", new_y="NEXT")
    pdf.ln(2)
    pdf.set_text_color(*pdf.TEXT)
    pdf.body("GEOMETRIE : rectangle dont la hauteur = f au CENTRE du sous-intervalle. "
             "L'erreur locale est O(h^3) au lieu de O(h^2) grace a la symetrie.")
    pdf.formula_box("Formule", "I = h * SUM(i=0 to n-1) f(xi + h/2)   ou  xi = a + i*h")
    pdf.formula_box("Erreur",  "E = (b-a)*h^2/24 * f''(c)   -- O(h^2)")
    pdf.good_box("Etonnamment, Milieu est 2x plus precis que les Trapezes (meme ordre O(h^2) "
                 "mais constante d'erreur 2 fois plus petite : h^2/24 vs h^2/12).")
    pdf.ln(2)

    pdf.add_page()

    # ---- TRAPEZES ----
    pdf.set_fill_color(20, 120, 60)
    pdf.set_text_color(*pdf.WHITE)
    pdf.set_font("Helvetica", "B", 10)
    pdf.cell(0, 7, "  METHODE 4 : TRAPEZES  -- Ordre O(h^2)",
             fill=True, new_x="LMARGIN", new_y="NEXT")
    pdf.ln(2)
    pdf.set_text_color(*pdf.TEXT)
    pdf.body("GEOMETRIE : au lieu de rectangles plats, on trace des segments droits "
             "entre les points de la courbe, formant des trapezes.")
    pdf.code(
        "  f(x) |   /|     /|\n"
        "       |  / |    / |\n"
        "       | /  |   /  |\n"
        "       |/   |  /   |\n"
        "       +----+--+---+--> x\n"
        "        Segments droits reliant les points xi"
    )
    pdf.formula_box("Formule",
        "I = h/2 * [f(x0) + 2*f(x1) + 2*f(x2) + ... + 2*f(x_{n-1}) + f(xn)]")
    pdf.formula_box("Erreur", "E = -(b-a)*h^2/12 * f''(c)   -- O(h^2)")
    pdf.body("Contrainte : aucune. Tres bon rapport simplicite/precision.")
    pdf.info_box("Les Trapezes = moyenne des Rectangles gauche et droit, ce qui explique "
                 "l'amelioration de O(h) a O(h^2).")
    pdf.ln(2)

    # ---- SIMPSON 1/3 ----
    pdf.set_fill_color(30, 80, 200)
    pdf.set_text_color(*pdf.WHITE)
    pdf.set_font("Helvetica", "B", 10)
    pdf.cell(0, 7, "  METHODE 5 : SIMPSON 1/3 (Regle de Simpson)  -- Ordre O(h^4)",
             fill=True, new_x="LMARGIN", new_y="NEXT")
    pdf.ln(2)
    pdf.set_text_color(*pdf.TEXT)
    pdf.body("GEOMETRIE : on approche la courbe par des PARABOLES (polynome degre 2) "
             "sur chaque paire de sous-intervalles [x_{2i}, x_{2i+2}].")
    pdf.formula_box("Formule",
        "I = h/3 * [f(x0) + 4*f(x1) + 2*f(x2) + 4*f(x3) + 2*f(x4) + ... + 4*f(x_{n-1}) + f(xn)]")
    pdf.formula_box("Coefficients", "Toujours : 1, [4,2]*, 4, 1  (pattern 1,4,2,4,2,...,4,1)")
    pdf.formula_box("Erreur", "E = -(b-a)*h^4/180 * f''''(c)   -- O(h^4)")
    pdf.warn_box("CONTRAINTE ABSOLUE : n doit etre PAIR. Si n est impair, "
                 "le serveur retourne une erreur.")
    pdf.good_box("O(h^4) : doubler n divise l'erreur par 16. Tres efficace pour les "
                 "fonctions regulieres. Meilleur choix pratique apres Gauss.")
    pdf.ln(2)

    # ---- SIMPSON 3/8 ----
    pdf.set_fill_color(110, 60, 190)
    pdf.set_text_color(*pdf.WHITE)
    pdf.set_font("Helvetica", "B", 10)
    pdf.cell(0, 7, "  METHODE 6 : SIMPSON 3/8  -- Ordre O(h^4)",
             fill=True, new_x="LMARGIN", new_y="NEXT")
    pdf.ln(2)
    pdf.set_text_color(*pdf.TEXT)
    pdf.body("GEOMETRIE : paraboles cubiques (polynome degre 3) sur des groupes de "
             "3 sous-intervalles. Variante moins courante de Simpson 1/3.")
    pdf.formula_box("Formule",
        "I = 3h/8 * [f(x0) + 3*f(x1) + 3*f(x2) + 2*f(x3) + 3*f(x4) + ... + f(xn)]")
    pdf.formula_box("Coefficients", "Pattern : 1, [3,3,2]*, 3, 3, 1")
    pdf.formula_box("Erreur", "E = -(b-a)*3h^4/80 * f''''(c)   -- O(h^4)")
    pdf.warn_box("CONTRAINTE : n doit etre multiple de 3.")
    pdf.info_box("Meme ordre que Simpson 1/3 mais constante d'erreur legerement differente. "
                 "En pratique, preferer Simpson 1/3 sauf si n est naturellement multiple de 3.")
    pdf.ln(2)

    pdf.add_page()

    # ---- GAUSS-LEGENDRE ----
    pdf.set_fill_color(180, 20, 90)
    pdf.set_text_color(*pdf.WHITE)
    pdf.set_font("Helvetica", "B", 10)
    pdf.cell(0, 7, "  METHODE 7 : GAUSS-LEGENDRE  -- Ordre O(h^{2n})  [MEILLEURE]",
             fill=True, new_x="LMARGIN", new_y="NEXT")
    pdf.ln(2)
    pdf.set_text_color(*pdf.TEXT)
    pdf.body("IDEE : plutot que de prendre des points EGALEMENT espaces, choisir les n "
             "points et leurs poids w_i de facon OPTIMALE pour minimiser l'erreur.")
    pdf.body(
        "CONSTRUCTION : sur [-1,1], les noeuds x_i sont les zeros du polynome de "
        "Legendre P_n(x). Les poids w_i sont calcules par la formule :\n"
        "   w_i = 2 / [(1 - xi^2) * [P'_n(xi)]^2]\n"
        "Sur [a,b], on fait un changement de variable : t = (b-a)/2 * s + (a+b)/2"
    )
    pdf.formula_box("Formule",
        "I = (b-a)/2 * SUM(i=1 to n) w_i * f((b-a)/2 * xi + (a+b)/2)")
    pdf.formula_box("Noeuds (n=3 sur [-1,1])",
        "x1=-0.7746, x2=0.0, x3=+0.7746  (zeros de P_3(x) = 5x^3/2 - 3x/2)")
    pdf.formula_box("Poids (n=3)",
        "w1 = w3 = 5/9 = 0.5556,   w2 = 8/9 = 0.8889")
    pdf.code(
        "  Exacte pour les polynomes de degre <= 2n-1 :\n"
        "  n=1 : exact pour les polynomes de degre <= 1 (lineaires)\n"
        "  n=2 : exact pour les polynomes de degre <= 3 (cubiques)\n"
        "  n=3 : exact pour les polynomes de degre <= 5\n"
        "  n=10 : exact pour les polynomes de degre <= 19\n"
        "\n"
        "  Pour sin(x) sur [0,pi] :\n"
        "  n=3  : erreur = 2.0e-7   (vs 8.2e-4 pour Trapezes n=3)\n"
        "  n=5  : erreur = 2.0e-12\n"
        "  n=10 : erreur = 2.2e-16  (limite de la precision machine !)"
    )
    pdf.good_box(
        "GAUSS AVEC 10 POINTS = TRAPEZES AVEC 10 MILLIONS DE POINTS. "
        "C'est la methode reine pour les fonctions regulieres (analytiques)."
    )
    pdf.warn_box("Limite : si f a des discontinuites ou des pics, Gauss perd son avantage. "
                 "Les autres methodes peuvent etre plus robustes dans ces cas.")
    pdf.ln(3)

    pdf.sec("Synthese integration -- Guide de choix")
    pdf.th(["Methode", "Ordre", "Contrainte sur n", "Constante erreur", "Recommande si..."],
           [35, 18, 30, 40, 67])
    synth_int = [
        ("Rect. gauche",  "O(h)",    "aucune",         "h/2 * f'",          "Illustration, pas pour calcul"),
        ("Rect. droit",   "O(h)",    "aucune",         "h/2 * f'",          "Illustration, pas pour calcul"),
        ("Milieu",        "O(h^2)",  "aucune",         "h^2/24 * f''",      "Meilleur rect., peu de points"),
        ("Trapezes",      "O(h^2)",  "aucune",         "h^2/12 * f''",      "Polyvalent, facile a coder"),
        ("Simpson 1/3",   "O(h^4)",  "n pair",         "h^4/180 * f''''",   "Fonctions regulieres"),
        ("Simpson 3/8",   "O(h^4)",  "n mult. de 3",   "3h^4/80 * f''''",   "Si n multiple de 3 naturellement"),
        ("Gauss-Legendre","O(h^2n)", "aucune (n<=500)","exponentielle",     "Meilleur precision absolue"),
    ]
    for i, r in enumerate(synth_int):
        pdf.tr(list(r), [35, 18, 30, 40, 67], alt=(i % 2 == 0), bold_first=True)

    # =========================================================================
    #  Output
    # =========================================================================
    out = r"c:\Users\HP\OneDrive\Bureau\MARIKO\PROJET_PERSO\Guide_NumIntegra.pdf"
    pdf.output(out)
    print(f"PDF genere : {out}")


if __name__ == "__main__":
    build()
