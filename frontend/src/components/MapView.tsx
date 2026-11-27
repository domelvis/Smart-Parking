'use client'

import { useEffect, useState } from 'react'
import { MapContainer, TileLayer, Marker, Popup } from 'react-leaflet'
import L from 'leaflet'
import 'leaflet/dist/leaflet.css'

const icon = L.icon({
  iconUrl: 'https://unpkg.com/leaflet@1.9.4/dist/images/marker-icon.png',
  shadowUrl: 'https://unpkg.com/leaflet@1.9.4/dist/images/marker-shadow.png',
  iconSize: [25, 41],
  iconAnchor: [12, 41],
})

interface Lot {
  id: number
  name: string
  address: string
  total_spots: number
  latitude: number
  longitude: number
}

export default function MapView() {
  const [lots, setLots] = useState<Lot[]>([])

  useEffect(() => {
    fetch(process.env.NEXT_PUBLIC_API_URL + '/api/parking/lots/')
      .then((res) => res.json())
      .then((data) => setLots(data))
      .catch(() => setLots([]))
  }, [])

  const center: [number, number] = lots.length > 0
    ? [lots[0].latitude, lots[0].longitude]
    : [-23.5505, -46.6333]

  return (
    <div style={{ height: '500px', width: '100%' }}>
      <MapContainer center={center} zoom={13} style={{ height: '100%', width: '100%' }}>
        <TileLayer
          url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
          attribution="&copy; OpenStreetMap contributors"
        />
        {lots.map((lot) => (
          <Marker key={lot.id} position={[lot.latitude, lot.longitude]} icon={icon}>
            <Popup>
              <strong>{lot.name}</strong><br />
              {lot.address}<br />
              {lot.total_spots} vagas
            </Popup>
          </Marker>
        ))}
      </MapContainer>
    </div>
  )
}
