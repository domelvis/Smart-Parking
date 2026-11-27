'use client'

import dynamic from 'next/dynamic'

const MapView = dynamic(() => import('@/components/MapView'), { ssr: false })

export default function MapaPage() {
  return (
    <main className="p-8">
      <h1 className="text-3xl font-bold mb-2">Mapa em Tempo Real</h1>
      <p className="text-gray-400 mb-8">Visualização interativa dos estacionamentos.</p>

      <div className="bg-surface rounded-lg p-4 border border-gray-800">
        <MapView />
      </div>
    </main>
  )
}
