import { useState, useEffect } from 'react'
import Plot from 'react-plotly.js'
import { getConvergence } from '../services/api'

const LAYOUT_BASE = {
  margin: { t: 30, r: 20, b: 40, l: 55 },
  paper_bgcolor: 'transparent',
  plot_bgcolor: '#f8faff',
  font: { family: 'system-ui, sans-serif', size: 11 },
  xaxis: { gridcolor: '#e2e8f0', zerolinecolor: '#cbd5e1' },
  yaxis: { gridcolor: '#e2e8f0', zerolinecolor: '#cbd5e1' },
  showlegend: true,
  legend: { x: 0.01, y: 0.99, bgcolor: 'rgba(255,255,255,0.8)', borderwidth: 1 },
}

const CONFIG = { displayModeBar: false, responsive: true }

export function FunctionPlot({ plotX, plotY, a, b }) {
  if (!plotX || plotX.length === 0) return null
  return (
    <div className="bg-white rounded-xl shadow p-4 mb-4">
      <h3 className="text-sm font-semibold text-navy mb-2">Courbe de f(x) avec aire sous la courbe</h3>
      <Plot
        data={[{
          x: plotX, y: plotY,
          type: 'scatter', mode: 'lines',
          line: { color: '#1e64c8', width: 2.5 },
          fill: 'tozeroy', fillcolor: 'rgba(30,100,200,0.12)',
          name: 'f(x)',
        }]}
        layout={{
          ...LAYOUT_BASE, height: 240,
          shapes: [
            { type: 'line', x0: a, x1: a, y0: 0, y1: 1, yref: 'paper',
              line: { color: '#ef4444', width: 1.5, dash: 'dot' } },
            { type: 'line', x0: b, x1: b, y0: 0, y1: 1, yref: 'paper',
              line: { color: '#ef4444', width: 1.5, dash: 'dot' } },
          ],
          annotations: [
            { x: a, y: 0, yref: 'paper', text: `a=${a}`, showarrow: false,
              font: { size: 9, color: '#ef4444' }, yshift: -14 },
            { x: b, y: 0, yref: 'paper', text: `b=${b}`, showarrow: false,
              font: { size: 9, color: '#ef4444' }, yshift: -14 },
          ],
        }}
        config={CONFIG}
        style={{ width: '100%' }}
      />
    </div>
  )
}

export function ConvergencePlot({ fnStr, a, b, method }) {
  const [data, setData] = useState(null)

  useEffect(() => {
    if (!fnStr) return
    getConvergence(fnStr, a, b, method).then(setData).catch(() => {})
  }, [fnStr, a, b, method])

  if (!data) return null

  return (
    <div className="bg-white rounded-xl shadow p-4 mb-4">
      <h3 className="text-sm font-semibold text-navy mb-2">Convergence — log(erreur) vs n</h3>
      <Plot
        data={[{
          x: data.n_values,
          y: data.errors.map(e => (e > 0 ? Math.log10(e) : null)),
          type: 'scatter', mode: 'lines+markers',
          line: { color: '#7c3aed', width: 2 },
          marker: { size: 6, color: '#7c3aed' },
          name: 'log₁₀(erreur)',
        }]}
        layout={{
          ...LAYOUT_BASE, height: 240,
          xaxis: { ...LAYOUT_BASE.xaxis, title: 'n (subdivisions)', type: 'log' },
          yaxis: { ...LAYOUT_BASE.yaxis, title: 'log₁₀(erreur)' },
        }}
        config={CONFIG}
        style={{ width: '100%' }}
      />
    </div>
  )
}

export function DerivativePlot({ plotX, plotY, plotDyExact, x0 }) {
  if (!plotX || plotX.length === 0) return null

  const traces = [{
    x: plotX, y: plotY,
    type: 'scatter', mode: 'lines',
    line: { color: '#1e64c8', width: 2 },
    name: 'f(x)',
  }]

  if (plotDyExact) {
    traces.push({
      x: plotX, y: plotDyExact,
      type: 'scatter', mode: 'lines',
      line: { color: '#e67e22', width: 2, dash: 'dash' },
      name: "f'(x) exacte",
    })
  }

  return (
    <div className="bg-white rounded-xl shadow p-4 mb-4">
      <h3 className="text-sm font-semibold text-navy mb-2">Courbe f(x) et f&apos;(x) exacte</h3>
      <Plot
        data={traces}
        layout={{
          ...LAYOUT_BASE, height: 240,
          shapes: [{
            type: 'line', x0: x0, x1: x0, y0: 0, y1: 1, yref: 'paper',
            line: { color: '#ef4444', width: 1.5, dash: 'dot' },
          }],
          annotations: [{
            x: x0, y: 0, yref: 'paper', text: `x₀=${x0}`,
            showarrow: false, font: { size: 9, color: '#ef4444' }, yshift: -14,
          }],
        }}
        config={CONFIG}
        style={{ width: '100%' }}
      />
    </div>
  )
}
