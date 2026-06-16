const inputStyle = {
  width: '100%', border: '1px solid #d1d5db', borderRadius: 8,
  padding: '7px 10px', fontSize: 13, outline: 'none',
}
const subLabel = { fontSize: 11, color: '#64748b', display: 'block', marginBottom: 4 }

export default function ParameterForm({ mode, params, onChange, cardStyle, labelStyle }) {
  const set = (key, val) => onChange({ ...params, [key]: val })

  return (
    <div style={cardStyle}>
      <label style={labelStyle}>Paramètres</label>

      {mode === 'integration' ? (
        <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr 1fr', gap: 10 }}>
          {[['a', 'Borne a'], ['b', 'Borne b'], ['n', 'Subdivisions n']].map(([k, lbl]) => (
            <div key={k}>
              <span style={subLabel}>{lbl}</span>
              <input type="number" value={params[k]} step={k === 'n' ? 1 : 'any'}
                min={k === 'n' ? 2 : undefined} max={k === 'n' ? 10000 : undefined}
                onChange={e => set(k, k === 'n' ? parseInt(e.target.value) : parseFloat(e.target.value))}
                style={inputStyle} />
            </div>
          ))}
        </div>
      ) : (
        <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 10 }}>
          {[['x0', 'Point x₀'], ['h', 'Pas h']].map(([k, lbl]) => (
            <div key={k}>
              <span style={subLabel}>{lbl}</span>
              <input type="number" value={params[k]} step="any"
                onChange={e => set(k, parseFloat(e.target.value))}
                style={inputStyle} />
            </div>
          ))}
        </div>
      )}
    </div>
  )
}
