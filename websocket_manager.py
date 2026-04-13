import asyncio
import json

class WebSocketManager:
    def __init__(self):
        self.active_connections = []

    async def connect(self, websocket):
        self.active_connections.append(websocket)

    async def disconnect(self, websocket):
        if websocket in self.active_connections:
            self.active_connections.remove(websocket)

    async def broadcast(self, message):
        for connection in self.active_connections:
            try:
                await connection.send(json.dumps(message))
            except Exception as e:
                print(f"Error broadcasting: {e}")
                await self.disconnect(connection)

websocket_manager = WebSocketManager()
