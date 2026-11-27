export function connectWebSocket(onMessage: (data: any) => void) {
  const wsUrl = process.env.NEXT_PUBLIC_WS_URL || 'ws://localhost:8000'
  const socket = new WebSocket(wsUrl + '/ws/parking/')

  socket.onmessage = (event) => {
    const data = JSON.parse(event.data)
    onMessage(data)
  }

  return socket
}
