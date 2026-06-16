import axios from 'axios'

const BASE = 'http://localhost:5000'

const api = axios.create({ baseURL: BASE })

export const getExamples = () => api.get('/examples').then(r => r.data)

export const postIntegrate = (payload) =>
  api.post('/integrate', payload).then(r => r.data)

export const postDerive = (payload) =>
  api.post('/derive', payload).then(r => r.data)

export const getConvergence = (fn, a, b, method) =>
  api.get('/convergence', { params: { function: fn, a, b, method } }).then(r => r.data)
