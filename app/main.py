# ~/trading_bot/app/main.py
from fastapi import FastAPI, HTTPException
from app.engine.session import BrokerRegistry

app = FastAPI()

# --- DATA MODELS ---
SUPPORTED_BROKERS = [
    {"id": "5paisa",   "name": "5Paisa",    "color": "#3b82f6", "type": "activity"},
    {"id": "zerodha",  "name": "Zerodha",   "color": "#ef4444", "type": "shield"},
    {"id": "angelone", "name": "Angel One", "color": "#f59e0b", "type": "activity"},
    {"id": "upstox",   "name": "Upstox",    "color": "#10b981", "type": "activity"},
]

STRATEGIES = [
    {"id": "strangle", "name": "Short Strangle", "desc": "Sells 3% OTM options based on Supertrend"},
    {"id": "condor",   "name": "Iron Condor",    "desc": "Risk-defined range bound strategy"},
]


# --- AUTH ---

@app.post("/auth/login")
async def login(data: dict):
    """Authenticates the user and returns a token."""
    email    = data.get("email", "").strip()
    password = data.get("password", "").strip()

    if not email or not password:
        raise HTTPException(status_code=400, detail="Email and password are required")

    # TODO: Replace with real DB lookup + password hash check + JWT
    return {
        "access_token": "mock-token-replace-with-real-jwt",
        "user": {"email": email},
    }


# --- BROKER CONFIG ---

@app.post("/broker/config")
async def broker_config(data: dict):
    """Receives broker credentials from BrokerSetup page and initialises the session."""
    broker = data.get("broker", "").strip()
    config = data.get("config", {})

    if not broker:
        raise HTTPException(status_code=400, detail="No broker specified")

    if broker == "5paisa":
        from app.brokers.five_paisa import FivePaisaBroker
        mapped_config = {
            "APP_NAME":       config.get("api_key", "").strip(),
            "USER_ID":        config.get("user_id", "").strip(),
            "PASSWORD":       config.get("password", "").strip(),
            "USER_KEY":       config.get("api_key", "").strip(),
            "ENCRYPTION_KEY": config.get("api_secret", "").strip(),
            "PHONE":          config.get("user_id", "").strip(),
            "PIN":            config.get("dob", "").strip(),
            "TOTP_SECRET":    config.get("totp_secret", "").strip(),
        }
        try:
            instance = FivePaisaBroker(mapped_config)
            BrokerRegistry.set_instance(broker, instance)
        except Exception as e:
            raise HTTPException(status_code=401, detail=str(e))

    elif broker == "zerodha":
        raise HTTPException(status_code=400, detail="Zerodha not yet implemented")

    else:
        raise HTTPException(status_code=400, detail=f"Broker '{broker}' is not supported")

    return {"status": "connected", "broker": broker}


# --- OTHER ENDPOINTS ---

@app.get("/brokers")
async def get_brokers():
    return SUPPORTED_BROKERS

@app.post("/connect")
async def connect_broker(data: dict):
    broker_id = data.get("broker")
    BrokerRegistry.set_instance(broker_id, {"status": "connected"})
    return {"status": "success", "broker": broker_id}

@app.get("/strategies")
async def get_strategies():
    return STRATEGIES

@app.get("/positions")
async def get_positions():
    return [
        {"symbol": "NIFTY 21MAY 18200 CE", "qty": -50, "avg_price": 42.10, "pnl":  450.0},
        {"symbol": "NIFTY 21MAY 18500 PE", "qty": -50, "avg_price": 35.40, "pnl": -125.0},
    ]

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
