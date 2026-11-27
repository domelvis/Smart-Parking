'use client'

import { useEffect, useState } from 'react'
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, Legend } from 'recharts'

interface Stats {
  lot_id: number
  lot_name: string
  total: number
  occupied: number
  free: number
  reserved: number
  occupancy_rate: number
}

export default function AnalyticsCharts() {
  const [stats, setStats] = useState<Stats[]>([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetch(process.env.NEXT_PUBLIC_API_URL + '/api/analytics/occupancy/')
      .then((res) => res.json())
      .then((data) => {
        setStats(data)
        setLoading(false)
      })
      .catch(() => setLoading(false))
  }, [])

  return (
    <div>
      <h2 className="text-xl font-semibold mb-4">Ocupação por Estacionamento</h2>

      {loading && <p className="text-gray-500">Carregando dados...</p>}
      {!loading && stats.length === 0 && (
        <p className="text-gray-500">Nenhum dado disponível ainda.</p>
      )}

      {!loading && stats.length > 0 && (
        <div style={{ width: '100%', height: 300 }}>
          <ResponsiveContainer>
            <BarChart data={stats}>
              <CartesianGrid strokeDasharray="3 3" stroke="#333" />
              <XAxis dataKey="lot_name" stroke="#999" />
              <YAxis stroke="#999" />
              <Tooltip contentStyle={{ backgroundColor: '#161616', border: '1px solid #333' }} />
              <Legend />
              <Bar dataKey="free" fill="#22c55e" name="Livres" />
              <Bar dataKey="occupied" fill="#ef4444" name="Ocupadas" />
              <Bar dataKey="reserved" fill="#eab308" name="Reservadas" />
            </BarChart>
          </ResponsiveContainer>
        </div>
      )}

      {!loading && stats.length > 0 && (
        <div className="mt-6 space-y-2">
          {stats.map((s) => (
            <div key={s.lot_id} className="p-3 bg-black/30 rounded border border-gray-800">
              <strong>{s.lot_name}</strong> — Taxa de ocupação: {s.occupancy_rate}%
            </div>
          ))}
        </div>
      )}
    </div>
  )
}
