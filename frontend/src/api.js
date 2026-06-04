import axios from 'axios'

const API = axios.create({ baseURL: process.env.REACT_APP_API_URL || 'http://localhost:5000/api' })

export async function login(payload){
  const r = await API.post('/auth/login', payload)
  return r.data
}

export async function getAnalytics(path){
  const r = await API.get(`/analytics/${path}`)
  return r.data
}

export default API
