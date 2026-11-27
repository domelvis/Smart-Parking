import Link from 'next/link'

export default function Sidebar() {
  return (
    <aside className="w-60 h-screen bg-surface border-r border-gray-800 fixed left-0 top-0 p-4">
      <h2 className="text-xl font-bold mb-6 text-white">Smart Parking</h2>
      <nav>
        <ul className="space-y-2">
          <li>
            <Link href="/" className="block px-3 py-2 rounded hover:bg-gray-800 text-gray-300 hover:text-white transition">
              Dashboard
            </Link>
          </li>
          <li>
            <Link href="/mapa" className="block px-3 py-2 rounded hover:bg-gray-800 text-gray-300 hover:text-white transition">
              Mapa
            </Link>
          </li>
          <li>
            <Link href="/analytics" className="block px-3 py-2 rounded hover:bg-gray-800 text-gray-300 hover:text-white transition">
              Analytics
            </Link>
          </li>
        </ul>
      </nav>
    </aside>
  )
}
