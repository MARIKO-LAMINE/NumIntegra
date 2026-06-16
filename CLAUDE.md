# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Projet

**NumIntegra** — Application web d'intégration et dérivation numérique interactive.
Auteur : **MARIKO Lamine** — Projet académique Analyse Numérique 2026.

Le cahier des charges complet est dans `Cahier_des_Charges_NumIntegra_v2.pdf`.

## Stack technique

- **Backend** : Python 3.11+, FastAPI, Uvicorn, SymPy, SciPy, NumPy, Pydantic
- **Frontend** : React.js 18, Plotly.js, MathJax, TailwindCSS, Axios

## Commandes

### Génération PDF (état actuel du repo)
```bash
# Regénérer le cahier des charges PDF
python generate_cdc_v2.py

# Dépendance requise
pip install fpdf2
```

### Backend (à créer dans backend/)
```bash
pip install -r backend/requirements.txt
uvicorn backend.main:app --reload --port 8000
# Swagger UI : http://localhost:8000/docs
```

### Frontend (à créer dans frontend/)
```bash
npm install
npm start        # http://localhost:3000
npm run build    # build de production
```

## Architecture prévue

```
numintegra/
├── backend/
│   ├── main.py          # Routes FastAPI + config CORS
│   ├── integration.py   # 6 méthodes : rectangle, trapèzes, Simpson 1/3, Simpson 3/8, milieu, Gauss-Legendre
│   ├── derivation.py    # 4 méthodes : forward, backward, central, ordre 2
│   ├── symbolic.py      # SymPy : parse f(x), valeur exacte, rendu LaTeX
│   └── schemas.py       # Modèles Pydantic pour validation API
└── frontend/
    └── src/
        ├── components/
        │   ├── FunctionInput.jsx    # Saisie + rendu LaTeX temps réel
        │   ├── ResultsTable.jsx     # Tableau comparatif (meilleure méthode en vert)
        │   ├── FunctionPlot.jsx     # Courbe f(x) + aire colorée
        │   └── ConvergencePlot.jsx  # log(erreur) vs log(n)
        └── services/api.js          # Appels HTTP Axios vers le backend
```

## API REST

| Endpoint | Corps JSON requis |
|---|---|
| `POST /integrate` | `function`, `a`, `b`, `n`, `methods[]` |
| `POST /derive` | `function`, `x0`, `h`, `methods[]` |
| `GET /examples` | — |

Les deux endpoints retournent `latex`, `exact` (SymPy) et `results` (objet par méthode avec `value`, `error_abs`, `error_rel`, `time_ms`).

## Règles importantes

- **Parsing SymPy** : toujours utiliser `sympify()` dans un bloc try/except, jamais `eval()` Python brut.
- **Référence d'erreur** : l'erreur est toujours calculée par rapport à la valeur exacte SymPy (`integrate` ou `diff`), jamais entre méthodes.
- **Simpson 1/3** : n doit être pair — valider côté API avant calcul.
- **Simpson 3/8** : n doit être multiple de 3 — valider côté API.
- **Gauss-Legendre** : limiter à n ≤ 500 nœuds pour éviter les temps de calcul trop longs.
- **Dérivation** : h doit être strictement positif, validé par Pydantic.

## Fichiers PDF

- `generate_cdc.py` — Version 1 du cahier des charges (basique)
- `generate_cdc_v2.py` — Version 2 complète (formules, UML, wireframes, risques, glossaire) — **version de référence**
- `Cahier_des_Charges_NumIntegra_v2.pdf` — Sortie PDF de `generate_cdc_v2.py`
