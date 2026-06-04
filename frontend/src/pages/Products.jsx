import React, {useEffect, useState} from 'react'
import axios from 'axios'

export default function Products(){
  const [list, setList] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  useEffect(()=>{
    setLoading(true)
    axios.get((process.env.REACT_APP_API_URL || 'http://localhost:5000') + '/api/products/')
      .then(r=>setList(r.data.products||[]))
      .catch(err=>{console.error(err); setError('Failed to load products')})
      .finally(()=>setLoading(false))
  },[])

  if (loading) return <div className="p-6 text-center">Loading products...</div>
  if (error) return <div className="p-6 text-red-600">{error}</div>

  return (
    <div className="bg-white p-4 rounded shadow">
      <h2 className="font-semibold mb-4">Products</h2>
      {list.length > 0 ? (
        <table className="w-full border-collapse">
          <thead><tr className="border-b"><th className="text-left py-2">Title</th><th className="text-left py-2">Category</th><th className="text-left py-2">Price</th></tr></thead>
          <tbody>
            {list.map(p=> <tr key={p.id} className="border-b"><td className="py-2">{p.title}</td><td>{p.category || 'Uncategorized'}</td><td>${p.price}</td></tr>)}
          </tbody>
        </table>
      ) : <p className="text-gray-500">No products yet</p>}
    </div>
  )
}
