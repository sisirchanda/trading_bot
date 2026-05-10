# ~/trading_bot/app/main.py
from fastapi import FastAPI, HTTPException
from app.engine.session import BrokerRegistry
from pydantic import BaseModel
from typing import List

app = FastAPI()

# --- DATA MODELS (The "Source of Truth") ---
SUPPORTED_BROKERS = [
    {"id": "5paisa", "name": "5Paisa", "color": "#3b82f6", "type": "activity"},
    {"id": "zerodha", "name": "Zerodha", "color": "#ef4444", "type": "shield"}
]

STRATEGIES = [
    {"id": "strangle", "name": "Short Strangle", "desc": "Sells 3% OTM options based on Supertrend"},
    {"id": "condor", "name": "Iron Condor", "desc": "Risk-defined range bound strategy"}
]

# --- API ENDPOINTS ---

@app.get("/brokers")
async def get_brokers():
    """Returns the list of broker cards for the Landing Page."""
    return SUPPORTED_BROKERS

@app.post("/connect")
async def connect_broker(data: dict):
    """Handles the connection logic when a broker card is clicked."""
    broker_id = data.get("broker")
    
    # Logic: Initialize the specific broker class
    # For now, we mock a successful session
    BrokerRegistry.set_instance(broker_id, {"status": "connected"})
    print(f"DEBUG: Session started for {broker_id}")
    return {"status": "success", "broker": broker_id}

@app.get("/strategies")
async def get_strategies():
    """Returns the strategies for the Dashboard sidebar."""
    return STRATEGIES

@app.get("/positions")
async def get_positions():
    """Returns open positions to the Dashboard main panel."""
    # This will eventually call BrokerRegistry.get_instance("5paisa").get_positions()
    return [
        {"symbol": "NIFTY 21MAY 18200 CE", "qty": -50, "avg_price": 42.10, "pnl": 450.0},
        {"symbol": "NIFTY 21MAY 18500 PE", "qty": -50, "avg_price": 35.40, "pnl": -125.0}
    ]

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
