import React, {useEffect, useState} from 'react'
import { LineChart, Line, XAxis, YAxis, Tooltip, ResponsiveContainer, BarChart, Bar, PieChart, Pie, Cell } from 'recharts'
import { getAnalytics } from '../api'

export default function Dashboard(){
  const [revenue, setRevenue] = useState([])
  const [monthly, setMonthly] = useState([])
  const [categories, setCategories] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  useEffect(()=>{
    setLoading(true)
    setError(null)
    Promise.all([
      getAnalytics('revenue_trends').then(r=>setRevenue(r.revenue_trends||[])).catch(err=>{console.error(err); setError('Failed to load revenue trends')}),
      getAnalytics('monthly_sales').then(r=>setMonthly(r.monthly_sales||[])).catch(err=>{console.error(err); setError('Failed to load monthly sales')}),
      getAnalytics('category_performance').then(r=>setCategories(r.category_performance||[])).catch(err=>{console.error(err); setError('Failed to load category performance')})
    ]).finally(()=>setLoading(false))
  },[])

  if (loading) return <div className="p-6 text-center">Loading dashboard...</div>
  if (error) return <div className="p-6 text-red-600">{error}</div>

  return (
    <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
      <div className="col-span-2 bg-white p-4 rounded shadow">
        <h3 className="font-semibold mb-2">Revenue Trends</h3>
        {revenue.length > 0 ? (
          <ResponsiveContainer width="100%" height={250}>
            <LineChart data={revenue}>
              <XAxis dataKey="month" />
              <YAxis />
              <Tooltip />
              <Line type="monotone" dataKey="revenue" stroke="#8884d8" />
            </LineChart>
          </ResponsiveContainer>
        ) : <p className="text-gray-500">No data available</p>}
      </div>

      <div className="bg-white p-4 rounded shadow">
        <h3 className="font-semibold mb-2">Category Performance</h3>
        {categories.length > 0 ? (
          <ResponsiveContainer width="100%" height={250}>
            <PieChart>
              <Pie data={categories} dataKey="revenue" nameKey="category" outerRadius={80} fill="#82ca9d">
                {categories.map((entry, index) => <Cell key={index} fill={["#8884d8","#82ca9d","#ffc658"][index%3]} />)}
              </Pie>
              <Tooltip />
            </PieChart>
          </ResponsiveContainer>
        ) : <p className="text-gray-500">No data available</p>}
      </div>

      <div className="col-span-1 md:col-span-3 bg-white p-4 rounded shadow">
        <h3 className="font-semibold mb-2">Monthly Sales</h3>
        {monthly.length > 0 ? (
          <ResponsiveContainer width="100%" height={250}>
            <BarChart data={monthly}><XAxis dataKey="month" /><YAxis /><Tooltip /><Bar dataKey="units" fill="#8884d8" /></BarChart>
          </ResponsiveContainer>
        ) : <p className="text-gray-500">No data available</p>}
      </div>
    </div>
  )
}
