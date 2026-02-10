from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from typing import Dict, List

router = APIRouter()

active_games: Dict[str, List[WebSocket]] = {}


@router.websocket("/chess/{game_id}")
async def chess_ws(websocket: WebSocket, game_id: str):
    await websocket.accept()

    if game_id not in active_games:
        active_games[game_id] = []

    active_games[game_id].append(websocket)

    try:
        while True:
            data = await websocket.receive_json()
            # Broadcast move to other players in the same game
            for conn in active_games[game_id]:
                if conn != websocket:
                    await conn.send_json(data)
    except WebSocketDisconnect:
        active_games[game_id].remove(websocket)
