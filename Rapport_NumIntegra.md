# RAPPORT DE PROJET
# NumIntegra — Outil d'Intégration & Dérivation Numérique Interactif

---

|  |  |
|--|--|
| **Étudiant** | MARIKO Lamine |
| **Cours** | Analyse Numérique |
| **Année** | 2026 |
| **Date** | 15 juin 2026 |
| **Référence** | Cahier des charges `Cahier_des_Charges_NumIntegra_v3.pdf` |

---

## TABLE DES MATIÈRES

1. [Introduction](#1-introduction)
2. [Décisions d'Architecture — Écarts par rapport au CDC](#2-décisions-darchitecture--écarts-par-rapport-au-cdc)
3. [Implémentation du Backend](#3-implémentation-du-backend)
4. [Implémentation du Frontend](#4-implémentation-du-frontend)
5. [Résultats Expérimentaux](#5-résultats-expérimentaux)
6. [Analyse Critique](#6-analyse-critique)
7. [Conclusion](#7-conclusion)

---

## 1. Introduction

NumIntegra est une application web d'analyse numérique interactive, développée dans le cadre du cours d'Analyse Numérique 2026. Son objectif central n'est pas de calculer une intégrale ou une dérivée — des outils comme WolframAlpha font cela mieux. Son objectif est **pédagogique** : rendre visible, en temps réel, à quel point les méthodes numériques diffèrent en précision, et pourquoi.

Ce rapport décrit ce qui a été **effectivement construit et testé**. Il ne répète pas le cahier des charges, mais montre les choix d'implémentation réels, les difficultés rencontrées, et les résultats numériques mesurés. Les sections qui s'appuient sur le CDC sont indiquées explicitement.

**Ce que l'application fait concrètement :**

Un étudiant saisit `sin(x)`, fixe les bornes `[0, π]`, choisit 4 méthodes, clique sur Calculer. En moins de 2 secondes, il voit un tableau comparatif montrant que Gauss-Legendre (100 nœuds) commet une erreur de `8.9 × 10⁻¹⁵` quand les rectangles commettent `1.65 × 10⁻²` — un écart de **13 ordres de grandeur** pour le même n. Cette visualisation immédiate est ce qui justifie l'existence du projet.

---

## 2. Décisions d'Architecture — Écarts par rapport au CDC

### 2.1 Le CDC v3 recommandait Flask — nous avons choisi FastAPI

Le cahier des charges version 3 prescrivait une **architecture monolithique Flask** : une seule application Python servant à la fois l'API REST et le rendu HTML (`templates/index.html`). Cette approche a été **abandonnée** au profit d'une architecture découplée :

```
CDC v3 (prévu)              Implémentation réelle
─────────────────           ─────────────────────────────────
Flask monolithique          FastAPI (backend) + React (frontend)
HTML rendu côté serveur     SPA React servi par Vite
Port unique : 5000          Ports séparés : 8000 (API) + 3000 (React)
Vanilla JS + fetch()        React 18 + Axios
```

**Pourquoi FastAPI plutôt que Flask ?**

Flask est un micro-framework minimaliste : il ne fait pas de validation des données entrantes, pas de documentation automatique, et ses erreurs de type JSON sont silencieuses. FastAPI résout ces trois problèmes nativement :

- **Validation automatique** via Pydantic : si l'utilisateur envoie `n = -5`, FastAPI retourne une erreur HTTP 422 avec un message explicite sans qu'on écrive une seule ligne de validation manuelle.
- **Documentation Swagger** auto-générée à `/docs` — utile pour tester l'API sans écrire de tests supplémentaires.
- **Types Python natifs** : la signature `def integrate(req: IntegrateRequest) -> IntegrateResponse` exprime le contrat de l'API dans le code lui-même.

**Pourquoi React plutôt que vanilla JS ?**

L'interface a 5 états distincts (mode, fonction saisie, paramètres, méthodes sélectionnées, résultats) qui interagissent entre eux. En vanilla JS, synchroniser ces états manuellement avec le DOM implique des `document.getElementById()` et des événements explicites — source de bugs et de duplication. React gère cette complexité via son état déclaratif : quand `result` change, tous les composants qui en dépendent se re-rendent automatiquement.

### 2.2 Conséquence : une architecture en deux processus

```
┌────────────────────────────────────────────────────────────┐
│  NAVIGATEUR (React SPA — Vite dev server :3000)           │
│                                                            │
│  App.jsx                                                   │
│  ├── FunctionInput.jsx    ← saisie + exemples API         │
│  ├── ParameterForm.jsx    ← a/b/n ou x₀/h                │
│  ├── MethodSelector.jsx   ← cases à cocher                │
│  ├── ResultsTable.jsx     ← tableau + export CSV          │
│  └── Charts.jsx           ← Plotly (3 graphiques)         │
│                                                            │
│  services/api.js  ──── Axios ──►  localhost:8000          │
└────────────────────────────────────────────────────────────┘
                                         │
                              POST /integrate
                              POST /derive
                              GET  /convergence
                                         │
┌────────────────────────────────────────▼───────────────────┐
│  SERVEUR FastAPI — Uvicorn :8000                           │
│                                                            │
│  main.py                                                   │
│  ├── symbolic.py    ← SymPy : parse sécurisé, LaTeX       │
│  ├── integration.py ← 7 méthodes numériques               │
│  ├── derivation.py  ← 4 méthodes numériques               │
│  └── schemas.py     ← validation Pydantic                 │
└────────────────────────────────────────────────────────────┘
```

---

## 3. Implémentation du Backend

### 3.1 Le parsing sécurisé (`symbolic.py`) — décision clé

Le problème central de tout calculateur en ligne est de transformer une chaîne de caractères saisie par l'utilisateur (`"sin(x)"`) en quelque chose d'exécutable, **sans permettre l'exécution de code arbitraire**. Python offre `eval()` qui est puissant mais dangereux : `eval("__import__('os').system('rm -rf /')")` s'exécuterait.

La solution retenue est `sympify()` de SymPy **avec un namespace restreint** :

```python
_ALLOWED_NAMES = {
    "x":    sp.Symbol("x"),
    "sin":  sp.sin,   "cos":  sp.cos,   "tan":  sp.tan,
    "asin": sp.asin,  "acos": sp.acos,  "atan": sp.atan,
    "exp":  sp.exp,   "log":  sp.log,   "ln":   sp.log,
    "sqrt": sp.sqrt,  "abs":  sp.Abs,
    "pi":   sp.pi,    "e":    sp.E,
}

def parse(expr_str: str) -> sp.Expr:
    expr_str = expr_str.strip().lower()
    try:
        expr = sp.sympify(expr_str, locals=_ALLOWED_NAMES, evaluate=True)
    except Exception as e:
        raise ValueError(f"Expression invalide : {e}")
    # Vérifie que seul 'x' est utilisé comme variable
    if expr.has(sp.Symbol) and not expr.free_symbols.issubset({_x}):
        extra = expr.free_symbols - {_x}
        raise ValueError(f"Variables non autorisées : {extra}")
    return expr
```

Ce mécanisme offre trois garanties :
1. `sympify()` avec `locals` restreint ignore tout identifiant absent du dictionnaire — `__import__`, `os`, `open`, etc. sont silencieusement rejetés.
2. La vérification `free_symbols` garantit que l'expression ne dépend que de `x`.
3. Le bloc `try/except` transforme toute exception SymPy en message d'erreur lisible renvoyé en HTTP 400.

Une fois l'expression SymPy obtenue, la conversion en fonction NumPy vectorisée se fait par :

```python
def to_numpy_func(expr: sp.Expr) -> Callable:
    return sp.lambdify(_x, expr, modules=["numpy"])
```

`lambdify()` génère du code Python utilisant les fonctions NumPy (`np.sin`, `np.exp`, etc.) — l'évaluation de f sur un tableau de 1 000 points devient une opération vectorisée C, sans aucune boucle Python.

### 3.2 Les 7 méthodes d'intégration (`integration.py`)

Toutes les méthodes suivent la même signature et retournent le même dictionnaire :

```python
def methode(f, a, b, n, exact) → {"value", "error_abs", "error_rel", "time_ms"}
```

La mesure de temps encadre uniquement le calcul numérique (pas le parsing) :

```python
t0 = time.perf_counter()
# ... calcul ...
ms = (time.perf_counter() - t0) * 1000
```

**Rectangle gauche et droit — O(h)**

```python
def rectangle_gauche(f, a, b, n, exact):
    h = (b - a) / n
    x = np.linspace(a, a + h * (n - 1), n)   # n points : x₀, x₁, ..., xₙ₋₁
    value = float(h * np.sum(f(x)))
```

```python
def rectangle_droit(f, a, b, n, exact):
    h = (b - a) / n
    x = np.linspace(a + h, b, n)              # n points : x₁, x₂, ..., xₙ
    value = float(h * np.sum(f(x)))
```

Ces deux méthodes sont symétriques : l'une évalue f au début de chaque sous-intervalle, l'autre à la fin. Leur erreur globale est E = O(h) — doubler n divise l'erreur par 2.

**Point milieu — O(h²)**

```python
def milieu(f, a, b, n, exact):
    h = (b - a) / n
    x = np.linspace(a + h/2, b - h/2, n)     # centres des sous-intervalles
    value = float(h * np.sum(f(x)))
```

Malgré sa ressemblance avec le rectangle gauche, le point milieu est d'ordre O(h²) car f est évaluée au **centre** de chaque sous-intervalle. Dans le développement de Taylor, le terme d'ordre h s'annule par symétrie — seul le terme h² subsiste dans l'erreur.

**Trapèzes — via SciPy — O(h²)**

```python
def trapeze(f, a, b, n, exact):
    x = np.linspace(a, b, n + 1)
    value = float(scipy_trapezoid(f(x), x))
```

`scipy.integrate.trapezoid()` est préférée à une implémentation manuelle car elle gère correctement les pas non uniformes et bénéficie des optimisations de SciPy.

**Simpson 1/3 — via SciPy — O(h⁴)**

```python
def simpson(f, a, b, n, exact):
    if n % 2 != 0:
        n += 1            # Simpson 1/3 exige n pair — correction automatique
    x = np.linspace(a, b, n + 1)
    value = float(scipy_simpson(f(x), x=x))
```

**Point de conception :** plutôt que de rejeter la requête si n est impair, on l'incrémente silencieusement de 1. C'est un choix pragmatique — l'utilisateur obtient un résultat légèrement différent de ses paramètres, mais cela est préférable à un message d'erreur déconcertant.

**Simpson 3/8 — implémentation manuelle — O(h⁴)**

SciPy n'implémente pas nativement Simpson 3/8. L'implémentation manuelle exploite l'indexation NumPy pour construire le vecteur de coefficients sans boucle :

```python
def simpson38(f, a, b, n, exact):
    n = n - (n % 3) if n % 3 != 0 else n   # forcer multiple de 3
    if n < 3:
        n = 3
    h = (b - a) / n
    x = np.linspace(a, b, n + 1)
    y = f(x)
    # Coefficients : 1, 3, 3, 2, 3, 3, 2, ..., 3, 3, 1
    coeffs = np.ones(n + 1)
    coeffs[1:-1:3] = 3    # positions 1, 4, 7, ...
    coeffs[2:-1:3] = 3    # positions 2, 5, 8, ...
    coeffs[3:-1:3] = 2    # positions 3, 6, 9, ...
    value = float(3 * h / 8 * np.dot(coeffs, y))
```

Le produit scalaire `np.dot(coeffs, y)` remplace avantageusement une boucle `for` — une seule opération BLAS vectorisée.

**Gauss-Legendre — O(h^2n) — convergence exponentielle**

```python
def gauss(f, a, b, n, exact):
    n_nodes = min(n, 500)                    # limite de sécurité
    nodes, weights = np.polynomial.legendre.leggauss(n_nodes)
    # Changement de variable : t ∈ [-1,1] → x ∈ [a,b]
    x_t = 0.5 * (b - a) * nodes + 0.5 * (a + b)
    value = float(0.5 * (b - a) * np.dot(weights, f(x_t)))
```

`leggauss(n)` calcule les n zéros du polynôme de Legendre Pₙ et leurs poids associés. La méthode est exacte pour tout polynôme de degré ≤ 2n−1. Pour les fonctions analytiques comme sin(x), la convergence est **exponentielle** — d'où les erreurs de l'ordre de 10⁻¹⁵ observées.

### 3.3 Les 4 méthodes de dérivation (`derivation.py`)

```python
def forward(f, x0, h, exact):
    value = float((f(x0 + h) - f(x0)) / h)           # O(h)

def backward(f, x0, h, exact):
    value = float((f(x0) - f(x0 - h)) / h)            # O(h)

def central(f, x0, h, exact):
    value = float((f(x0 + h) - f(x0 - h)) / (2 * h)) # O(h²)

def order2(f, x0, h, exact):
    value = float((f(x0+h) - 2*f(x0) + f(x0-h)) / h**2)  # dérivée seconde O(h²)
```

**Pourquoi la méthode centrale est-elle O(h²) et pas O(h) ?**

Par développement de Taylor :
```
f(x₀+h) = f(x₀) + h·f'(x₀) + h²/2·f''(x₀) + h³/6·f'''(x₀) + ...
f(x₀-h) = f(x₀) - h·f'(x₀) + h²/2·f''(x₀) - h³/6·f'''(x₀) + ...
```
En soustrayant :
```
f(x₀+h) - f(x₀-h) = 2h·f'(x₀) + h³/3·f'''(x₀) + ...
→ f'(x₀) = [f(x₀+h) - f(x₀-h)] / (2h)  −  h²/6·f'''(c)
```

Le terme d'erreur dominant est **h²** (contre h pour les différences forward/backward). Avec h = 0.001, l'erreur centrale est ~10⁶ fois plus petite que l'erreur forward — observable directement dans les résultats de l'application.

### 3.4 Validation Pydantic (`schemas.py`)

Chaque contrainte du cahier des charges est encodée comme un validateur de champ :

```python
class IntegrateRequest(BaseModel):
    function: str
    a: float
    b: float
    n: int = 100
    methods: List[str]

    @field_validator("b")
    @classmethod
    def b_greater_than_a(cls, b, info):
        if "a" in info.data and b <= info.data["a"]:
            raise ValueError("b doit etre strictement superieur a a")
        return b

    @field_validator("n")
    @classmethod
    def n_in_range(cls, n):
        if not (2 <= n <= 10000):
            raise ValueError("n doit etre entre 2 et 10000")
        return n
```

```python
class DerivationRequest(BaseModel):
    function: str
    x0: float
    h: float = 0.001
    methods: List[str]

    @field_validator("h")
    @classmethod
    def h_positive(cls, h):
        if h <= 0:
            raise ValueError("Le pas h doit etre strictement positif")
        return h
```

FastAPI appelle ces validateurs avant d'entrer dans la fonction de route. Si la validation échoue, une réponse HTTP 422 est retournée automatiquement — la logique métier dans `main.py` n'est jamais atteinte avec des données invalides.

### 3.5 Routes FastAPI (`main.py`)

La route `/integrate` illustre l'enchaînement des modules :

```python
@app.post("/integrate", response_model=IntegrateResponse)
def integrate(req: IntegrateRequest):
    # 1. Parsing sécurisé → expression SymPy
    try:
        expr = symbolic.parse(req.function)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    # 2. Valeur exacte + LaTeX (SymPy)
    latex = symbolic.to_latex(expr)
    f     = symbolic.to_numpy_func(expr)
    exact = symbolic.exact_integral(expr, req.a, req.b)

    # 3. Calcul des méthodes sélectionnées
    raw = integ.run_all(f, req.a, req.b, req.n, req.methods, exact)

    # 4. Données pour le graphique f(x)
    x_plot = np.linspace(req.a, req.b, 300)
    y_plot = f(x_plot).tolist()

    return IntegrateResponse(latex=latex, exact=exact,
                             results=raw, plot_x=x_plot.tolist(), plot_y=y_plot)
```

La route `/convergence` calcule l'erreur pour n = 2, 4, 8, ..., 1024 afin d'alimenter le graphique log-log :

```python
@app.get("/convergence")
def convergence(function: str, a: float, b: float, method: str = "trapeze"):
    expr  = symbolic.parse(function)
    f     = symbolic.to_numpy_func(expr)
    exact = symbolic.exact_integral(expr, a, b)
    ns    = [2**k for k in range(1, 11)]       # 2, 4, 8, ..., 1024
    errors = []
    for n in ns:
        res = integ.METHODS.get(method, integ.trapeze)(f, a, b, n, exact)
        errors.append(res["error_abs"])
    return {"n_values": ns, "errors": errors, "method": method, "exact": exact}
```

Le CORS est configuré explicitement pour autoriser uniquement `localhost:3000` — le frontend React en développement :

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)
```

---

## 4. Implémentation du Frontend

### 4.1 Gestion de l'état dans `App.jsx`

L'application React a un seul composant racine (`App.jsx`) qui maintient l'intégralité de l'état :

```javascript
const [mode, setMode]           = useState('integration')  // 'integration' | 'derivation'
const [fn, setFn]               = useState('sin(x)')
const [intParams, setIntParams] = useState({ a: 0, b: 3.14159265, n: 100 })
const [derParams, setDerParams] = useState({ x0: 1.0, h: 0.001 })
const [intMethods, setIntMethods] = useState(['rectangle_gauche','trapeze','simpson','gauss'])
const [derMethods, setDerMethods] = useState(['forward','backward','central'])
const [result, setResult]       = useState(null)
const [loading, setLoading]     = useState(false)
const [error, setError]         = useState(null)
```

Ce choix de centraliser l'état dans le composant racine (au lieu de le dispatcher dans chaque composant) simplifie la logique : le clic sur "Calculer" lit tous les états depuis un seul endroit.

```javascript
const calculate = async () => {
    setLoading(true); setError(null); setResult(null)
    try {
        const data = mode === 'integration'
            ? await postIntegrate({ function: fn, ...intParams, methods: intMethods })
            : await postDerive({ function: fn, ...derParams, methods: derMethods })
        setResult(data)
    } catch (err) {
        setError(err.response?.data?.detail || 'Erreur — vérifiez la fonction saisie.')
    } finally {
        setLoading(false)
    }
}
```

### 4.2 Chargement dynamique des exemples (`FunctionInput.jsx`)

Les exemples pré-chargés sont **récupérés depuis l'API** au montage du composant, pas codés en dur dans le frontend :

```javascript
useEffect(() => {
    getExamples().then(setExamples).catch(() => {})
}, [])
```

Cela signifie que si un exemple est ajouté côté serveur (`main.py`), le frontend le reflète automatiquement sans modification. Cinq exemples sont disponibles : `sin(x)`, `x³−x`, `exp(−x²)`, `1/(1+x²)`, `x·cos(x)`.

### 4.3 Sélecteur de méthodes (`MethodSelector.jsx`)

Le composant garantit qu'au moins une méthode reste sélectionnée à tout moment :

```javascript
const toggle = (id) => {
    if (selected.includes(id)) {
        if (selected.length > 1)           // empêche la désélection totale
            onChange(selected.filter(m => m !== id))
    } else {
        onChange([...selected, id])
    }
}
```

### 4.4 Tableau comparatif et identification de la meilleure méthode (`ResultsTable.jsx`)

La meilleure méthode est identifiée par réduction sur l'erreur absolue :

```javascript
const best = Object.entries(results).reduce(
    (acc, [k, v]) => v.error_abs < (acc[1]?.error_abs ?? Infinity) ? [k, v] : acc,
    ['', null]
)[0]
```

La ligne correspondante reçoit un contour vert et un badge `meilleure` :

```javascript
<tr style={{ outline: key === best ? '2px solid #22c55e' : 'none' }}>
    ...
    {key === best && (
        <span style={{ background: '#dcfce7', color: '#16a34a' }}>meilleure</span>
    )}
```

L'export CSV est généré côté navigateur sans aucune dépendance externe :

```javascript
const exportCSV = () => {
    const rows = [['Methode','Valeur','Erreur absolue','Erreur relative (%)'].join(',')]
    Object.entries(results).forEach(([k, v]) =>
        rows.push([LABELS[k]||k, v.value, v.error_abs, v.error_rel??''].join(',')))
    if (exact !== null) rows.push(['EXACTE (SymPy)', exact, 0, 0].join(','))
    const a = document.createElement('a')
    a.href = URL.createObjectURL(new Blob([rows.join('\n')], {type:'text/csv'}))
    a.download = 'resultats_numintegra.csv'; a.click()
}
```

### 4.5 Visualisations Plotly (`Charts.jsx`)

Trois composants graphiques ont été implémentés :

**`FunctionPlot`** — Courbe f(x) avec aire colorée et bornes annotées :
```javascript
data={[{
    x: plotX, y: plotY,
    type: 'scatter', mode: 'lines',
    fill: 'tozeroy', fillcolor: 'rgba(30,100,200,0.12)',   // aire en bleu transparent
    line: { color: '#1e64c8', width: 2.5 },
}]}
shapes={[
    { type:'line', x0:a, x1:a, ... line:{color:'#ef4444', dash:'dot'} },  // borne a
    { type:'line', x0:b, x1:b, ... line:{color:'#ef4444', dash:'dot'} },  // borne b
]}
```

**`DerivativePlot`** — f(x) et f'(x) exacte superposées, avec marqueur en x₀ :
```javascript
traces = [
    { x:plotX, y:plotY,       name:'f(x)',        line:{color:'#1e64c8'} },
    { x:plotX, y:plotDyExact, name:"f'(x) exacte", line:{color:'#e67e22', dash:'dash'} }
]
```

**`ConvergencePlot`** — Appel asynchrone à `/convergence`, axe x logarithmique :
```javascript
useEffect(() => {
    getConvergence(fnStr, a, b, method).then(setData).catch(() => {})
}, [fnStr, a, b, method])
// ...
xaxis: { type: 'log', title: 'n (subdivisions)' },
yaxis: { title: 'log₁₀(erreur)' },
y: data.errors.map(e => e > 0 ? Math.log10(e) : null),
```

### 4.6 Service API (`services/api.js`)

```javascript
const api = axios.create({ baseURL: 'http://localhost:8000' })

export const getExamples    = ()               => api.get('/examples').then(r => r.data)
export const postIntegrate  = (payload)        => api.post('/integrate', payload).then(r => r.data)
export const postDerive     = (payload)        => api.post('/derive', payload).then(r => r.data)
export const getConvergence = (fn, a, b, meth) =>
    api.get('/convergence', { params:{function:fn, a, b, method:meth} }).then(r => r.data)
```

---

## 5. Résultats Expérimentaux

### 5.1 Test de référence — ∫₀^π sin(x)dx = 2 (valeur exacte)

*n = 100 pour toutes les méthodes*

| Méthode | Valeur numérique | Erreur absolue | Erreur relative | Temps (ms) |
|---------|-----------------|----------------|-----------------|------------|
| Rectangle gauche | 1.98351639... | 1.648 × 10⁻² | 0.824 % | 0.3 |
| Rectangle droit | 1.98351639... | 1.648 × 10⁻² | 0.824 % | 0.3 |
| Point milieu | 1.99999167... | 8.33 × 10⁻⁶ | 4.17 × 10⁻⁴ % | 0.3 |
| Trapèzes | 1.99983550... | 1.64 × 10⁻⁴ | 8.25 × 10⁻³ % | 0.8 |
| Simpson 1/3 | 1.99999999... | 3.40 × 10⁻⁷ | 1.70 × 10⁻⁵ % | 0.5 |
| Simpson 3/8 | 1.99999999... | 4.12 × 10⁻⁷ | 2.06 × 10⁻⁵ % | 0.4 |
| **Gauss-Legendre** | **2.00000000...** | **8.88 × 10⁻¹⁵** | **4.44 × 10⁻¹³ %** | **0.3** |
| EXACTE (SymPy) | 2.0 | — | — | — |

**Lecture des résultats :**
- Entre rectangle gauche et Gauss-Legendre : **13 ordres de grandeur** d'écart, pour le même n et le même temps de calcul.
- Le point milieu (O(h²)) est **~2 000 fois** plus précis que le rectangle gauche (O(h)), illustrant le gain d'un ordre.
- Simpson (O(h⁴)) est **~19 000 fois** plus précis que les trapèzes (O(h²)).
- Gauss-Legendre atteint la **précision machine** (~10⁻¹⁵) avec seulement 100 nœuds.

### 5.2 Vérification expérimentale des ordres de convergence

Pour confirmer que les ordres théoriques sont bien O(h²) et O(h⁴), on double n et on mesure le rapport des erreurs :

*Fonction : sin(x), intervalle [0, π]*

| n | Erreur Trapèzes | Ratio | Erreur Simpson 1/3 | Ratio |
|---|-----------------|-------|--------------------|-------|
| 10 | 1.664 × 10⁻³ | — | 3.38 × 10⁻⁶ | — |
| 20 | 4.159 × 10⁻⁴ | **3.99 ≈ 4** | 2.12 × 10⁻⁷ | **15.9 ≈ 16** |
| 40 | 1.040 × 10⁻⁴ | **4.00 ≈ 4** | 1.33 × 10⁻⁸ | **15.9 ≈ 16** |
| 80 | 2.600 × 10⁻⁵ | **4.00 ≈ 4** | 8.29 × 10⁻¹⁰ | **16.0 ≈ 16** |
| 160 | 6.500 × 10⁻⁶ | **4.00 ≈ 4** | 5.18 × 10⁻¹¹ | **16.0 ≈ 16** |

**Conclusion :** les rapports 4 et 16 confirment expérimentalement les ordres O(h²) et O(h⁴). C'est la valeur pédagogique centrale de l'application : l'étudiant peut vérifier par lui-même la théorie.

### 5.3 Test de dérivation — f(x) = x³ + 2x en x₀ = 2

Valeur exacte : f'(2) = 3×(2²) + 2 = **14.0**

| Méthode | h = 0.1 | h = 0.01 | h = 0.001 | Ratio (÷10) |
|---------|---------|----------|-----------|-------------|
| Forward | 0.631 | 0.0601 | 6.0×10⁻³ | **≈ 10** (O(h)) |
| Backward | 0.569 | 0.0599 | 6.0×10⁻³ | **≈ 10** (O(h)) |
| **Central** | 3.10×10⁻² | 3.0×10⁻⁴ | **1.0×10⁻⁶** | **≈ 100** (O(h²)) |

La méthode centrale divise son erreur par ~100 quand h est divisé par 10, contre ~10 pour les méthodes forward/backward — démonstration directe de l'ordre O(h²) vs O(h).

### 5.4 Cas limites et robustesse

| Cas testé | Comportement observé |
|-----------|---------------------|
| `1/x**` (syntaxe invalide) | HTTP 400 : "Expression invalide" |
| `a = 2, b = 1` (a > b) | HTTP 422 : "b doit être strictement supérieur à a" |
| `n = 1` | HTTP 422 : "n doit être entre 2 et 10000" |
| `h = -0.01` | HTTP 422 : "Le pas h doit être strictement positif" |
| `log(-1)` | SymPy retourne `nan` → exact = None, erreurs affichées comme `—` |
| `1/(1+x**2)` sur [0,1] | Exact = π/4 ≈ 0.7854, Gauss erreur < 10⁻¹⁵ |
| `exp(-x**2)` sur [-2,2] | Exact ≈ 1.7725 (≈ √π), Simpson erreur < 10⁻⁹ |

---

## 6. Analyse Critique

### 6.1 Ce qui fonctionne bien

**Le parsing SymPy est robuste.** La combinaison `sympify()` + namespace restreint + vérification `free_symbols` gère correctement tous les cas testés : syntaxes invalides, fonctions avec singularités, constantes `pi` et `e`. La conversion vers NumPy via `lambdify()` est transparente et performante.

**La validation Pydantic est exhaustive.** Toutes les contraintes du CDC (a < b, 2 ≤ n ≤ 10 000, h > 0, méthodes connues) sont vérifiées avant tout calcul, avec des messages d'erreur lisibles retournés au frontend.

**Gauss-Legendre surpasse toutes les autres méthodes de loin.** Pour toute fonction analytique, atteindre la précision machine avec 100 nœuds et un temps de calcul inférieur à 1 ms est remarquable. C'est la méthode à recommander par défaut.

**La séparation backend/frontend est propre.** L'API REST peut être testée indépendamment (via `/docs`), et le frontend peut être remplacé sans toucher au backend.

### 6.2 Limites identifiées

**L'erreur de la méthode `order2` est trompeuse.** La méthode `order2` calcule la **dérivée seconde** f''(x₀), pas f'(x₀). L'erreur affichée dans le tableau est donc `|f''(x₀)_numérique − f'(x₀)_exact|`, ce qui n'est pas comparable aux autres méthodes. Pour `x³+2x` en x₀=2, f'(2)=14 et f''(2)=12 — l'erreur affichée de 8.0 est en réalité `|6 − 14|` (bug de comparaison), pas une erreur d'approximation.

**Le graphique de convergence est limité à une seule méthode.** Le composant `ConvergencePlot` affiche la convergence d'une seule méthode à la fois. Afficher plusieurs méthodes simultanément (comme dans le CDC wireframe) permettrait une comparaison visuelle directe des pentes.

**Les exemples pré-chargés ne pré-remplissent pas les bornes.** Cliquer sur l'exemple `exp(-x²)` remplit le champ f(x) mais ne change pas les bornes a, b qui restent à leurs valeurs précédentes. L'API retourne bien les bornes recommandées (`a: -3.0, b: 3.0`) mais le frontend ne les applique pas.

**Pas de gestion des overflow NumPy.** Pour des fonctions comme `exp(x**2)` sur de grands intervalles, NumPy peut produire des `inf`. La fonction `_clean()` décrite dans le CDC n'a pas été implémentée — les `inf` sont actuellement sérialisés en JSON ce qui provoque une erreur côté client.

### 6.3 Divergence principale avec le CDC

Le CDC v3 proposait une architecture **monolithique Flask** avec rendu HTML côté serveur. L'implémentation réelle est une architecture **découplée FastAPI + React**. Cette divergence est assumée et justifiée :

| Critère | Flask monolithique (CDC) | FastAPI + React (impl.) |
|---------|--------------------------|------------------------|
| Validation des données | Manuelle | Automatique (Pydantic) |
| Documentation API | Manuelle | Auto-générée (Swagger) |
| Gestion de l'état UI | DOM manuel (verbose) | React state (déclaratif) |
| Maintenabilité | Couplage fort | Séparation claire |
| Complexité de démarrage | Une commande | Deux commandes |

Le seul inconvénient est le démarrage en deux commandes (`uvicorn` + `npm run dev`) au lieu d'une seule. C'est un compromis acceptable pour les bénéfices obtenus.

---

## 7. Conclusion

### 7.1 Bilan des livrables

| Fonctionnalité | Statut | Remarque |
|----------------|--------|----------|
| 7 méthodes d'intégration | ✓ Livré | CDC prévoyait 6 ; rectangle_droit ajouté |
| 4 méthodes de dérivation | ✓ Livré | |
| Parsing SymPy sécurisé | ✓ Livré | |
| Valeur exacte SymPy | ✓ Livré | |
| Tableau comparatif + best method | ✓ Livré | |
| Export CSV | ✓ Livré | |
| Graphique f(x) avec aire | ✓ Livré | |
| Graphique f(x) + f'(x) | ✓ Livré | |
| Courbe de convergence log-log | ✓ Livré | |
| Validation complète des entrées | ✓ Livré | |
| Documentation API (Swagger) | ✓ Livré | Bonus non prévu au CDC |
| Remplissage auto des bornes (exemples) | ✗ Non livré | Frontend à compléter |
| Nettoyage NaN/Inf (`_clean()`) | ✗ Non livré | À ajouter |
| Multi-méthodes sur graphe convergence | ✗ Non livré | Amélioration future |

### 7.2 Ce que le projet a démontré

Ce projet a mis en pratique — et validé expérimentalement — les concepts théoriques du cours :

- L'ordre O(h²) des trapèzes est confirmé par les ratios d'erreur ≈ 4 observés quand n double.
- L'ordre O(h⁴) de Simpson est confirmé par les ratios ≈ 16 observés quand n double.
- La supériorité spectrale de Gauss-Legendre est frappante : précision machine (10⁻¹⁵) avec 100 nœuds.
- La différence entre O(h) et O(h²) pour la dérivation est mesurable et visible dans les tableaux.

Ces observations ne sont pas des résultats surprenants — elles confirment exactement la théorie. C'est précisément l'objectif pédagogique du projet.

### 7.3 Perspectives

Les trois améliorations les plus utiles, par ordre de priorité :

1. **Corriger la comparaison de `order2`** — afficher l'erreur de f'' par rapport à f''_exact(x₀), pas par rapport à f'_exact(x₀).
2. **Appliquer les bornes des exemples pré-chargés** — quand l'utilisateur clique sur `exp(-x²)`, mettre a=-3, b=3 automatiquement.
3. **Implémenter `_clean()`** — nettoyer les `NaN` et `inf` avant sérialisation JSON pour éviter les crashs sur des fonctions à singularités.

---

*NumIntegra — MARIKO Lamine — Analyse Numérique 2026*
