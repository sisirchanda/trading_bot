

class SuperTrendStrategy:

    NIFTY50_STOCKS = [
            "RELIANCE", "TCS", "HDFCBANK", "INFY", "ICICIBANK",
            "HINDUNILVR", "ITC", "SBIN", "BHARTIARTL", "KOTAKBANK",
            "DRREDDY", "DIVISLAB", "BAJFINANCE", "TATACONSUM"
            ]

    def __init__(self, broker):
        self.broker = broker

    scanners = [StockScanner(sym, broker, CONFIG) for sym in NIFTY50_STOCKS]


