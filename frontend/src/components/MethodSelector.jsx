const INT_METHODS = [
  { id: 'rectangle_gauche', label: 'Rectangle gauche/droit' },
  { id: 'trapeze',          label: 'Trapèzes' },
  { id: 'simpson',          label: 'Simpson 1/3' },
  { id: 'simpson38',        label: 'Simpson 3/8' },
  { id: 'milieu',           label: 'Milieu de points' },
  { id: 'gauss',            label: 'Gauss-Legendre' },
]
const DER_METHODS = [
  { id: 'forward',  label: 'Forward — O(h)' },
  { id: 'backward', label: 'Backward — O(h)' },
  { id: 'central',  label: 'Central — O(h²)' },
  { id: 'order2',   label: 'Dérivée seconde' },
]

export default function MethodSelector({ mode, selected, onChange, cardStyle, labelStyle }) {
  const methods = mode === 'integration' ? INT_METHODS : DER_METHODS

  const toggle = (id) => {
    if (selected.includes(id)) {
      if (selected.length > 1) onChange(selected.filter(m => m !== id))
    } else {
      onChange([...selected, id])
    }
  }

  return (
    <div style={cardStyle}>
      <label style={labelStyle}>Méthodes à comparer</label>
      <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 8 }}>
        {methods.map(m => {
          const active = selected.includes(m.id)
          return (
            <button key={m.id} onClick={() => toggle(m.id)}
              style={{
                display: 'flex', alignItems: 'center', gap: 8,
                padding: '8px 12px', borderRadius: 10, cursor: 'pointer',
                border: active ? '1.5px solid #1e64c8' : '1.5px solid #e2e8f0',
                background: active ? '#1e64c8' : '#f8fafc',
                color: active ? '#fff' : '#475569',
                fontSize: 12, fontWeight: 500, transition: 'all .15s', textAlign: 'left',
              }}>
              <span style={{
                width: 16, height: 16, borderRadius: 4, flexShrink: 0,
                border: active ? '2px solid rgba(255,255,255,0.6)' : '2px solid #cbd5e1',
                background: active ? 'rgba(255,255,255,0.25)' : '#fff',
                display: 'flex', alignItems: 'center', justifyContent: 'center',
              }}>
                {active && <span style={{ fontSize: 10, color: '#fff', lineHeight: 1 }}>✓</span>}
              </span>
              {m.label}
            </button>
          )
        })}
      </div>
    </div>
  )
}
