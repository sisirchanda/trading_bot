from datetime import datetime, timedelta
import sys
import os
import pandas as pd
parent_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.append(parent_dir)

from database.db_client import DBConnector

class MarketDataModel:

    def __init__(self, broker):
        if broker is None:
            raise ValueError(f"MarketDataModel MUST require Broker Instance")
        self.broker = broker
    

    def get_days_on_interval(self, interval=2):
        dates = []
        current = datetime.now() - timedelta(days=1)
        while len(dates) < (interval):
            if current.weekday() < 5:  # Mon-Fri
                dates.append(current.strftime("%Y-%m-%d"))
            current -= timedelta(days=1)
        return dates[0], dates[interval-1]

    def fetch_load_nifty50_data(self, symbol, timeframe):
        to_date, from_date = self.get_days_on_interval(interval=50)
        df = self.broker.get_historical_data(symbol, from_date, to_date)
        df['datetime'] = pd.to_datetime(df['datetime'])


        # 2. Prepare data for bulk insert
        records = []
        for _, row in df.iterrows():
            records.append((
                symbol,
                row['datetime'],
                symbol,
                row['datetime'],
                row['open'],
                row['high'],
                row['low'],
                row['close'],
                row['volume'],
                'ADMIN',
                'ADMIN'
            ))
        # 3. MERGE statement to avoid duplicate errors
        print (f"data frame received from broker = {df}")
        sql = """
                MERGE INTO market_data t
                USING (SELECT :1 as sym, :2 as c_time FROM dual) s
                ON (t.symbol = s.sym AND t.candle_time = s.c_time)
                WHEN NOT MATCHED THEN
                INSERT (symbol, candle_time, open, high, low, close, volume, created_by, last_updated_by)
                VALUES (:3, :4, :5, :6, :7, :8, :9, :10, :11)
            """
        try:
            connector = DBConnector()
            conn = connector.get_connection()
            cursor = conn.cursor()
            cursor.execute("ALTER SESSION DISABLE PARALLEL DML")
            cursor.executemany(sql, records)
            conn.commit()
            print(f"Successfully saved {len(records)} rows for {symbol}")
        except Exception as e:
            print(f"Database error: {e}")
        finally:
            cursor.close()
            conn.close()


if __name__ == "__main__":
    model = MarketDataModel("NONE")
    to_date, from_date = model.get_days_on_interval()
    print(f"from date={from_date}, to date={to_date}")
