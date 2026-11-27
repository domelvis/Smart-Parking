'use client'

import { useEffect, useState } from 'react'
import { connectWebSocket } from '@/lib/websocket'

interface Spot {
  id: number
  code: string
  status: string
}

export default function RealtimeGrid() {
  const [spots, setSpots] = useState<Spot[]>([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetch(process.env.NEXT_PUBLIC_API_URL + '/api/parking/spots/')
      .then((res) => res.json())
      .then((data) => {
        setSpots(data)
        setLoading(false)
      })
      .catch(() => setLoading(false))

    const socket = connectWebSocket((update) => {
      setSpots((prev) =>
        prev.map((spot) =>
          spot.id === update.spot_id ? { ...spot, status: update.status } : spot
        )
      )
    })

    return () => socket.close()
  }, [])

  const statusColor = (status: string) => {
    if (status === 'free') return 'bg-green-600'
    if (status === 'occupied') return 'bg-red-600'
    return 'bg-yellow-600'
  }

  return (
    <div>
      <h2 className="text-xl font-semibold mb-4">Vagas em Tempo Real</h2>

      {loading && <p className="text-gray-500">Carregando vagas...</p>}
      {!loading && spots.length === 0 && (
        <p className="text-gray-500">Nenhuma vaga cadastrada ainda.</p>
      )}

      <div className="grid grid-cols-5 gap-3">
        {spots.map((spot) => (
          <div
            key={spot.id}
            className={`${statusColor(spot.status)} rounded-lg p-4 text-center font-bold text-white`}
          >
            {spot.code}
          </div>
        ))}
      </div>
    </div>
  )
}
