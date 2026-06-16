const LABELS = {
  rectangle_gauche: 'Rectangle gauche/droit',
  trapeze: 'Trapèzes',
  simpson: 'Simpson 1/3',
  simpson38: 'Simpson 3/8',
  milieu: 'Point milieu',
  gauss: 'Gauss-Legendre',
  forward: 'Forward',
  backward: 'Backward',
  central: 'Central',
  order2: 'Dérivée seconde',
}

const fmt = (n) => {
  if (n === null || n === undefined || isNaN(n)) return '—'
  if (Math.abs(n) < 1e-4 || Math.abs(n) > 1e6) return n.toExponential(3)
  return n.toFixed(8)
}

const fmtE = (n) => {
  if (n === null || n === undefined || isNaN(n)) return '—'
  return n.toExponential(2)
}

export default function ResultsTable({ results, exact, mode }) {
  if (!results || Object.keys(results).length === 0) return null

  const best = Object.entries(results).reduce(
    (acc, [k, v]) => v.error_abs < (acc[1]?.error_abs ?? Infinity) ? [k, v] : acc,
    ['', null]
  )[0]

  const exportCSV = () => {
    const rows = [['Methode', 'Valeur', 'Erreur absolue', 'Erreur relative (%)'].join(',')]
    Object.entries(results).forEach(([k, v]) =>
      rows.push([LABELS[k] || k, v.value, v.error_abs, v.error_rel ?? ''].join(',')))
    if (exact !== null) rows.push(['EXACTE (SymPy)', exact, 0, 0].join(','))
    const a = document.createElement('a')
    a.href = URL.createObjectURL(new Blob([rows.join('\n')], { type: 'text/csv' }))
    a.download = 'resultats_numintegra.csv'; a.click()
  }

  const thS = { padding: '10px 14px', textAlign: 'left', fontSize: 12, fontWeight: 600,
                background: '#0f2040', color: '#fff', whiteSpace: 'nowrap' }
  const tdS = (i) => ({ padding: '9px 14px', fontSize: 12,
                         background: i % 2 === 0 ? '#f8fafc' : '#fff',
                         borderBottom: '1px solid #f1f5f9' })

  return (
    <div style={{ background: '#fff', borderRadius: 14, boxShadow: '0 2px 10px rgba(0,0,0,0.07)',
                  padding: '18px 20px', marginBottom: 16 }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 12 }}>
        <span style={{ fontSize: 13, fontWeight: 600, color: '#1e293b' }}>Tableau comparatif</span>
        <button onClick={exportCSV}
          style={{ fontSize: 11, padding: '4px 12px', background: '#f0fdf4', color: '#16a34a',
                   border: '1px solid #bbf7d0', borderRadius: 20, cursor: 'pointer' }}>
          ↓ Exporter CSV
        </button>
      </div>

      {exact !== null && (
        <div style={{ marginBottom: 12, padding: '8px 14px', background: '#eff6ff',
                      borderRadius: 8, fontSize: 13, color: '#1e40af' }}>
          Valeur exacte (SymPy) :&nbsp;
          <strong style={{ fontFamily: 'monospace' }}>{fmt(exact)}</strong>
        </div>
      )}

      <div style={{ overflowX: 'auto', borderRadius: 10, border: '1px solid #e2e8f0' }}>
        <table style={{ width: '100%', borderCollapse: 'collapse' }}>
          <thead>
            <tr>
              <th style={{ ...thS, borderRadius: '10px 0 0 0' }}>Méthode</th>
              <th style={{ ...thS, textAlign: 'right' }}>Valeur numérique</th>
              <th style={{ ...thS, textAlign: 'right' }}>Erreur absolue</th>
              {mode === 'integration' && <th style={{ ...thS, textAlign: 'right' }}>Erreur relative</th>}
              <th style={{ ...thS, textAlign: 'right', borderRadius: '0 10px 0 0' }}>Temps (ms)</th>
            </tr>
          </thead>
          <tbody>
            {Object.entries(results).map(([key, val], i) => (
              <tr key={key} style={{ outline: key === best ? '2px solid #22c55e' : 'none',
                                     outlineOffset: -2 }}>
                <td style={tdS(i)}>
                  <span style={{ fontWeight: 500, color: '#1e293b' }}>{LABELS[key] || key}</span>
                  {key === best && (
                    <span style={{ marginLeft: 8, fontSize: 10, padding: '2px 7px',
                                   background: '#dcfce7', color: '#16a34a', borderRadius: 10 }}>
                      meilleure
                    </span>
                  )}
                </td>
                <td style={{ ...tdS(i), textAlign: 'right', fontFamily: 'monospace', color: '#0f172a' }}>
                  {fmt(val.value)}
                </td>
                <td style={{ ...tdS(i), textAlign: 'right', fontFamily: 'monospace', color: '#dc2626' }}>
                  {fmtE(val.error_abs)}
                </td>
                {mode === 'integration' && (
                  <td style={{ ...tdS(i), textAlign: 'right', fontFamily: 'monospace', color: '#ea580c' }}>
                    {val.error_rel != null ? val.error_rel.toFixed(4) + ' %' : '—'}
                  </td>
                )}
                <td style={{ ...tdS(i), textAlign: 'right', color: '#64748b' }}>{val.time_ms}</td>
              </tr>
            ))}
            {exact !== null && (
              <tr style={{ background: '#eff6ff' }}>
                <td style={{ padding: '9px 14px', fontSize: 12, fontWeight: 700, color: '#1e40af' }}>
                  EXACTE (SymPy)
                </td>
                <td style={{ padding: '9px 14px', textAlign: 'right', fontFamily: 'monospace',
                             fontWeight: 700, color: '#1e40af', fontSize: 12 }}>
                  {fmt(exact)}
                </td>
                <td style={{ padding: '9px 14px', textAlign: 'right', color: '#93c5fd', fontSize: 12 }}>—</td>
                {mode === 'integration' && (
                  <td style={{ padding: '9px 14px', textAlign: 'right', color: '#93c5fd', fontSize: 12 }}>—</td>
                )}
                <td style={{ padding: '9px 14px', textAlign: 'right', color: '#93c5fd', fontSize: 12 }}>—</td>
              </tr>
            )}
          </tbody>
        </table>
      </div>
    </div>
  )
}
