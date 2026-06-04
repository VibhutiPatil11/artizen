import React, {useState} from 'react'
import { useNavigate } from 'react-router-dom'
import { login } from '../api'

export default function Login(){
  const [username, setUsername] = useState('')
  const [password, setPassword] = useState('')
  const navigate = useNavigate()

  async function handle(e){
    e.preventDefault()
    try{
      const data = await login({username, password})
      localStorage.setItem('token', data.access_token)
      navigate('/')
    }catch(err){
      alert('Login failed')
    }
  }

  return (
    <div className="max-w-md mx-auto bg-white p-6 rounded">
      <h2 className="text-xl mb-4">Login</h2>
      <form onSubmit={handle} className="flex flex-col gap-3">
        <input value={username} onChange={e=>setUsername(e.target.value)} placeholder="username" className="p-2 border" />
        <input value={password} onChange={e=>setPassword(e.target.value)} placeholder="password" type="password" className="p-2 border" />
        <button className="bg-blue-600 text-white p-2 rounded">Login</button>
      </form>
    </div>
  )
}
