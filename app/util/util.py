from pathlib import Path
import sys
import os
parent_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.append(parent_dir)
from database.db_client import DBConnector
import yaml


class Util:

    def __init__(self):
        current_dir = Path(__file__).resolve().parent
        root_dir = current_dir.parent.parent
        self.broker_config_path = root_dir / "cred" / "broker_configs.yaml"

    def load_config(self):
        
        if self.broker_config_path is None:
            raise ValueError(f"Broker configuration path is NOT set")

        if not self.broker_config_path.exists():
            raise FileNotFoundError(f"Config file not found at: {self.broker_config_path}")

        with open(self.broker_config_path, 'r') as file:
            try:
                return yaml.safe_load(file)
            except yaml.YAMLError as e:
                raise ValueError(f"Error while loading broker config with error = {e}")
    
    def get_nifty50_watchlist(self):
        connector = DBConnector()
        conn = connector.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT symbol, strike_interval, lot_size FROM stock_master WHERE is_active = 'Y'")
        watchlist = []

        for row in cursor:
            watchlist.append({
            "symbol": row[0],
            "interval": row[1],
            "lot_size": row[2]
            })
        cursor.close()
        conn.close()
        return watchlist

# Test function
if __name__ == "__main__":
    try:
        util = Util()
        watchList = util.get_nifty50_watchlist()
        print(f"Watch List = {watchList}")
    
    except Exception as e:
        print(f"Connection failed: {e}")
