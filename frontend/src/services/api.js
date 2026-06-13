import axios from 'axios'

const api = axios.create({
  baseURL: import.meta.env.VITE_API_URL || '/api',
  timeout: 60000,
  headers: { 'Content-Type': 'application/json' },
})

export const analyzeThreat = async (input) => {
  const { data } = await api.post('/analyze', { input })
  return data
}

export const getHealth = async () => {
  const { data } = await api.get('/health')
  return data
}
