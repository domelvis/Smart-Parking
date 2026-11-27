'use client'

import RealtimeGrid from '@/components/RealtimeGrid'

export default function Home() {
  return (
    <main className="p-8">
      <h1 className="text-3xl font-bold mb-2">Smart Parking</h1>
      <p className="text-gray-400 mb-8">Sistema inteligente de estacionamento em tempo real.</p>

      <div className="bg-surface rounded-lg p-6 border border-gray-800">
        <RealtimeGrid />
      </div>
    </main>
  )
}
