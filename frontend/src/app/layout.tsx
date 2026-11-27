import './globals.css'
import Sidebar from '@/components/Sidebar'

export const metadata = {
  title: 'Smart Parking',
  description: 'Sistema inteligente de estacionamento',
}

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="pt-br">
      <body>
        <Sidebar />
        <div className="ml-60 min-h-screen">
          {children}
        </div>
      </body>
    </html>
  )
}
