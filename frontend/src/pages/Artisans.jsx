import React, {useEffect, useState} from 'react'
import axios from 'axios'

export default function Artisans(){
  const [list, setList] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  useEffect(()=>{
    setLoading(true)
    axios.get((process.env.REACT_APP_API_URL || 'http://localhost:5000') + '/api/artisans/')
      .then(r=>setList(r.data.artisans||[]))
      .catch(err=>{console.error(err); setError('Failed to load artisans')})
      .finally(()=>setLoading(false))
  },[])

  if (loading) return <div className="p-6 text-center">Loading artisans...</div>
  if (error) return <div className="p-6 text-red-600">{error}</div>

  return (
    <div className="bg-white p-4 rounded shadow">
      <h2 className="font-semibold mb-4">Artisans</h2>
      {list.length > 0 ? (
        <ul>
          {list.map(a=> <li key={a.id} className="border-b py-2">{a.name} — {a.location || 'Location not specified'}</li>)}
        </ul>
      ) : <p className="text-gray-500">No artisans yet</p>}
    </div>
  )
}
