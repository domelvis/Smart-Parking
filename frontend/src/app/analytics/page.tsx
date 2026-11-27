import AnalyticsCharts from '@/components/AnalyticsCharts'

export default function AnalyticsPage() {
  return (
    <main className="p-8">
      <h1 className="text-3xl font-bold mb-2">Analytics</h1>
      <p className="text-gray-400 mb-8">Estatísticas de ocupação em tempo real.</p>

      <div className="bg-surface rounded-lg p-6 border border-gray-800">
        <AnalyticsCharts />
      </div>
    </main>
  )
}
