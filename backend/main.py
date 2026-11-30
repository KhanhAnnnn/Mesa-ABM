"""FastAPI application entrypoint for Decentralized Resource Sharing Simulation V1.2."""

from __future__ import annotations

import asyncio
from contextlib import asynccontextmanager

from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware

from backend.adapters.simulation_adapter import adapter
from backend.api.v1 import router as v1_router
from backend.websocket.manager import ws_manager


@asynccontextmanager
async def lifespan(app: FastAPI):
    ws_manager.set_event_loop(asyncio.get_running_loop())
    yield
    adapter.pause()


app = FastAPI(
    title="Decentralized Resource Sharing Simulation API",
    version="1.2.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:5175",
        "http://127.0.0.1:5175",
        "http://localhost:4173",
        "http://127.0.0.1:4173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(v1_router)


@app.websocket("/ws/simulation")
async def simulation_websocket(websocket: WebSocket) -> None:
    await ws_manager.connect(websocket)
    try:
        # Send immediate full snapshot upon connect/reconnect without re-stepping
        snap = adapter.get_snapshot()
        await ws_manager.send_json(
            websocket,
            {
                "type": "snapshot",
                "simulation_id": snap["simulation_id"],
                "step": snap["step"],
                "data": snap,
            },
        )
        while True:
            # Keep connection open; handle ping/sync requests if sent
            msg = await websocket.receive_text()
            if msg == "sync":
                snap = adapter.get_snapshot()
                await ws_manager.send_json(
                    websocket,
                    {
                        "type": "snapshot",
                        "simulation_id": snap["simulation_id"],
                        "step": snap["step"],
                        "data": snap,
                    },
                )
    except WebSocketDisconnect:
        ws_manager.disconnect(websocket)
    except Exception:
        ws_manager.disconnect(websocket)
