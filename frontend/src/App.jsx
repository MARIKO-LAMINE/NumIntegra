import { useState } from 'react'
import './App.css'
import FunctionInput from './components/FunctionInput'
import MethodSelector from './components/MethodSelector'
import ParameterForm from './components/ParameterForm'
import ResultsTable from './components/ResultsTable'
import { FunctionPlot, DerivativePlot } from './components/Charts'
import { postIntegrate, postDerive } from './services/api'

const DEFAULT_INT_PARAMS = { a: 0, b: 3.14159265, n: 100 }
const DEFAULT_DER_PARAMS = { x0: 1.0, h: 0.001 }
const DEFAULT_INT_METHODS = ['rectangle_gauche', 'trapeze', 'simpson', 'gauss']
const DEFAULT_DER_METHODS = ['forward', 'backward', 'central']

const S = {
  page:    { minHeight: '100vh', background: '#f1f5f9', fontFamily: 'system-ui, sans-serif' },
  header:  { background: '#0f2040', color: '#fff', padding: '0', boxShadow: '0 2px 12px rgba(0,0,0,0.2)' },
  hInner:  { maxWidth: 1200, margin: '0 auto', padding: '14px 32px', display: 'flex', alignItems: 'center', justifyContent: 'space-between' },
  hTitle:  { fontSize: 22, fontWeight: 700, letterSpacing: 1, margin: 0 },
  hSub:    { fontSize: 11, color: '#93c5fd', marginTop: 2 },
  hRight:  { textAlign: 'right', fontSize: 12, color: '#93c5fd', lineHeight: 1.6 },
  hName:   { color: '#fff', fontWeight: 600, fontSize: 13 },
  main:    { maxWidth: 1200, margin: '0 auto', padding: '28px 32px', display: 'grid', gridTemplateColumns: '340px 1fr', gap: 24, alignItems: 'start' },
  card:    { background: '#fff', borderRadius: 14, boxShadow: '0 2px 10px rgba(0,0,0,0.07)', padding: '18px 20px', marginBottom: 16 },
  label:   { fontSize: 12, fontWeight: 600, color: '#334155', display: 'block', marginBottom: 8 },
  tabs:    { display: 'flex', background: '#fff', borderRadius: 14, boxShadow: '0 2px 10px rgba(0,0,0,0.07)', overflow: 'hidden', marginBottom: 16 },
  tabA:    { flex: 1, padding: '12px 0', textAlign: 'center', fontSize: 13, fontWeight: 600, cursor: 'pointer', border: 'none', background: '#1e64c8', color: '#fff', transition: 'all .2s' },
  tabI:    { flex: 1, padding: '12px 0', textAlign: 'center', fontSize: 13, fontWeight: 600, cursor: 'pointer', border: 'none', background: '#fff', color: '#94a3b8', transition: 'all .2s' },
  btn:     { width: '100%', padding: '13px 0', background: '#1e64c8', color: '#fff', border: 'none', borderRadius: 12, fontWeight: 700, fontSize: 14, cursor: 'pointer', letterSpacing: .5, boxShadow: '0 4px 14px rgba(30,100,200,0.3)', transition: 'background .2s' },
  btnDis:  { width: '100%', padding: '13px 0', background: '#93c5fd', color: '#fff', border: 'none', borderRadius: 12, fontWeight: 700, fontSize: 14, cursor: 'not-allowed', letterSpacing: .5 },
  err:     { marginTop: 12, padding: '10px 14px', background: '#fef2f2', border: '1px solid #fecaca', color: '#dc2626', borderRadius: 10, fontSize: 13 },
  empty:   { display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', height: 300, color: '#94a3b8', gap: 12 },
  latex:   { background: '#fff', borderRadius: 14, boxShadow: '0 2px 10px rgba(0,0,0,0.07)', padding: '14px 20px', marginBottom: 16, textAlign: 'center' },
}

export default function App() {
  const [mode, setMode]         = useState('integration')
  const [fn, setFn]             = useState('sin(x)')
  const [intParams, setIntParams] = useState(DEFAULT_INT_PARAMS)
  const [derParams, setDerParams] = useState(DEFAULT_DER_PARAMS)
  const [intMethods, setIntMethods] = useState(DEFAULT_INT_METHODS)
  const [derMethods, setDerMethods] = useState(DEFAULT_DER_METHODS)
  const [result, setResult]     = useState(null)
  const [loading, setLoading]   = useState(false)
  const [error, setError]       = useState(null)

  const switchMode = (m) => { setMode(m); setResult(null); setError(null) }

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

  return (
    <div style={S.page}>

      {/* ── HEADER ── */}
      <header style={S.header}>
        <div style={S.hInner}>
          <div>
            <div style={S.hTitle}>NumIntegra</div>
            <div style={S.hSub}>Intégration &amp; Dérivation Numérique</div>
          </div>
          <div style={S.hRight}>
            <div style={S.hName}>MARIKO Lamine</div>
            <div>Analyse Numérique · 2026</div>
          </div>
        </div>
      </header>

      {/* ── MAIN GRID ── */}
      <div style={S.main}>

        {/* ── COLONNE GAUCHE ── */}
        <div>
          {/* Onglets */}
          <div style={S.tabs}>
            <button style={mode === 'integration' ? S.tabA : S.tabI} onClick={() => switchMode('integration')}>
              ∫ &nbsp;Intégration
            </button>
            <button style={mode === 'derivation' ? S.tabA : S.tabI} onClick={() => switchMode('derivation')}>
              f′ &nbsp;Dérivation
            </button>
          </div>

          <FunctionInput value={fn} onChange={setFn} cardStyle={S.card} labelStyle={S.label} />
          <ParameterForm mode={mode}
            params={mode === 'integration' ? intParams : derParams}
            onChange={mode === 'integration' ? setIntParams : setDerParams}
            cardStyle={S.card} labelStyle={S.label} />
          <MethodSelector mode={mode}
            selected={mode === 'integration' ? intMethods : derMethods}
            onChange={mode === 'integration' ? setIntMethods : setDerMethods}
            cardStyle={S.card} labelStyle={S.label} />

          <button style={loading ? S.btnDis : S.btn} onClick={calculate} disabled={loading}>
            {loading ? '⏳  Calcul en cours…'
              : mode === 'integration' ? '∫  Calculer l\'intégrale' : 'f′  Calculer la dérivée'}
          </button>

          {error && <div style={S.err}>⚠ {error}</div>}
        </div>

        {/* ── COLONNE DROITE ── */}
        <div>
          {!result && !loading && (
            <div style={S.empty}>
              <span style={{ fontSize: 56, color: '#cbd5e1' }}>∫</span>
              <span style={{ fontSize: 14 }}>Saisissez une fonction et cliquez sur Calculer</span>
            </div>
          )}

          {result && (
            <>
              <div style={S.latex}>
                <div style={{ fontSize: 11, color: '#94a3b8', marginBottom: 6 }}>Fonction parsée</div>
                <code style={{ fontSize: 17, color: '#1e64c8', fontFamily: 'monospace' }}>{result.latex}</code>
              </div>

              <ResultsTable results={result.results} exact={result.exact} mode={mode} />

              {mode === 'integration' && result.plot_x && (
                <FunctionPlot plotX={result.plot_x} plotY={result.plot_y}
                  a={intParams.a} b={intParams.b} />
              )}
              {mode === 'derivation' && result.plot_x && (
                <DerivativePlot plotX={result.plot_x} plotY={result.plot_y}
                  plotDyExact={result.plot_dy_exact} x0={derParams.x0} />
              )}
            </>
          )}
        </div>
      </div>
    </div>
  )
}
