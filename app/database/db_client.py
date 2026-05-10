import oracledb
import os
from dotenv import load_dotenv

class DBConnector:

    def __init__(self):
        load_dotenv()
        self.connection = self.__get_connection()

    def get_connection(self):
        return self.connection


    def __get_connection(self):
        # Path where you unzipped the wallet
        wallet_path = os.getenv("WALLET_PATH")
    
        # In 'Thin' mode, we point to the wallet and the DSN
        # The DSN name is found in 'tnsnames.ora' inside your wallet zip
        # It usually looks like: tradingdb_high
    
        conn = oracledb.connect(
                user=os.getenv("DB_USER"),
                password=os.getenv("DB_PASS"),
                dsn=os.getenv("DB_DSN"), 
                config_dir=wallet_path,
                wallet_location=wallet_path,
                wallet_password=os.getenv("DB_PASS")
        )
        return conn

# Test function
if __name__ == "__main__":
    try:
        connector = DBConnector()
        c = connector.get_connection()
        print("Successfully connected to Oracle Autonomous DB!")
        c.close()
    except Exception as e:
        print(f"Connection failed: {e}")


