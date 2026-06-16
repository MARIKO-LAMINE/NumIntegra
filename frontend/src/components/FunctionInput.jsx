import { useState, useEffect } from 'react'
import { getExamples } from '../services/api'

export default function FunctionInput({ value, onChange, cardStyle, labelStyle }) {
  const [examples, setExamples] = useState([])

  useEffect(() => {
    getExamples().then(setExamples).catch(() => {})
  }, [])

  return (
    <div style={cardStyle}>
      <label style={labelStyle}>Fonction f(x)</label>
      <input
        type="text"
        value={value}
        onChange={e => onChange(e.target.value)}
        placeholder="ex : sin(x), x**3 - x, exp(-x**2)"
        style={{
          width: '100%', border: '1px solid #d1d5db', borderRadius: 8,
          padding: '8px 12px', fontSize: 14, fontFamily: 'monospace',
          outline: 'none', transition: 'border-color .15s',
        }}
        onFocus={e => e.target.style.borderColor = '#3b82f6'}
        onBlur={e => e.target.style.borderColor = '#d1d5db'}
      />
      {examples.length > 0 && (
        <div style={{ marginTop: 10, display: 'flex', flexWrap: 'wrap', gap: 6, alignItems: 'center' }}>
          <span style={{ fontSize: 11, color: '#94a3b8' }}>Exemples :</span>
          {examples.map(ex => (
            <button key={ex.label} onClick={() => onChange(ex.function)}
              style={{
                fontSize: 11, padding: '3px 10px', background: '#eff6ff',
                color: '#1e64c8', borderRadius: 20, cursor: 'pointer',
                border: '1px solid #bfdbfe', fontFamily: 'monospace',
              }}>
              {ex.label}
            </button>
          ))}
        </div>
      )}
    </div>
  )
}
