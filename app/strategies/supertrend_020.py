from pathlib import Path
import sys
import os
parent_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.append(parent_dir)
from database.db_client import DBConnector
from indicators.supertrend import SuperTrendIndicator
import pandas as pd
from datetime import datetime


class SuperTrendStrategy:

    NIFTY50_STOCKS = [
            "RELIANCE", "TCS", "HDFCBANK", "INFY", "ICICIBANK",
            "HINDUNILVR", "ITC", "SBIN", "BHARTIARTL", "KOTAKBANK",
            "DRREDDY", "DIVISLAB", "BAJFINANCE", "TATACONSUM"
            ]

    def __init__(self, broker):
        self.broker = broker
        self.broker_name = "FIVE_PAISA"


    def __getwarmup_candles(self, symbol, nbr_of_candle=150):
        db_connector = DBConnector()
        conn = db_connector.get_connection()

        query = """
                SELECT symbol, candle_time, open, high, low, close, volume
                FROM market_data
                WHERE symbol = :1
                ORDER BY candle_time ASC
                FETCH FIRST :2 ROWS ONLY
        """

        df = pd.read_sql(query, conn, params=[symbol, nbr_of_candle])
        conn.close()
        return df

    def check_position(self, symbol):
        db_connector = DBConnector()
        conn = db_connector.get_connection()

        query = """
            select decode(count(tl.trade_id),0,'N','Y') as position_exists, tl.trade_id, tl.trade_type, tl.price, pl.position_id, pl.position_name 
            FROM trade_lists tl, position_lists pl
            WHERE tl.symbol = :1 
            AND tl.position_name = pl.position_name
            AND pl.status = 'O'
            GROUP BY tl.trade_id, tl.trade_type, tl.price, pl.position_id, pl.position_name
            FETCH FIRST 1 ROW ONLY
        """

        df = pd.read_sql(query, conn, params=[symbol])
        df.columns = df.columns.str.lower()
        conn.close()
        if df.empty:
            return 'N', "", "", "", "", ""
        else:
            return df.iloc[0]['position_exists'], df.iloc[0]['trade_id'], df.iloc[0]['trade_type'], df.iloc[0]['price'], df.iloc[0]['position_id'], df.iloc[0]['position_name']
        #print(f"data frame = {df}")
        #return df.iloc[0]['POSITION_EXISTS']
        

    def execute(self):
        pass

    def execute_back_test(self, symbol):
        full_df = self.__getwarmup_candles(symbol,300)
        if full_df.empty:
            raise ValueError(f"There is not enough data for back test for the symbol {symbol}")
        full_df.columns = full_df.columns.str.lower()
        warmup_count = 150
        history_df = full_df.iloc[:warmup_count].copy()
        simulation_df = full_df.iloc[warmup_count:].copy()
        print(f"Starting Backtest for {symbol}...")

        st_indicator = SuperTrendIndicator(period=20, multiplier=2)
        
        for i in range(len(simulation_df)):
            new_candle = simulation_df.iloc[[i]]
            history_df = pd.concat([history_df, new_candle], ignore_index=True)
            
            df_with_signals = st_indicator.calculate(history_df)
            last_row = df_with_signals.iloc[-1]
            prev_row = df_with_signals.iloc[-2]

            current_signal = last_row['signal']
            current_price = last_row['close']

            active_position, trade_id, trade_type, entry_price, postion_id, position_name = self.check_position(symbol)

            if active_position in "Y":
                is_reverse = current_signal != "" and current_signal != trade_type

                is_sl_hit = False
                
                # Rule: Exit on 10-point premium drop (Simulated via Spot for backtest)
                # (In live trading, you'd check the actual option LTP)

                if trade_type == 'BUY':
                    is_sl_hit = current_price <= (entry_price - 10)
                else:
                    is_sl_hit = current_price >= (entry_price + 10)

                if is_reverse or is_sl_hit:
                    reason = "REVERSE" if is_reverse else "STOP_LOSS"
                    print(f"EXIT: {symbol} at {current_price} | Reason: {reason}")
                    # Log Exit to Oracle DB
                    self.enter_exit_trade(symbol, position_name, current_signal, "EXIT", current_price, "EXIT")
                    return 0
            elif current_signal != prev_row['signal'] and current_signal != "":
                target_strike = current_price#current_price * 1.03 if current_signal == "BUY" else current_price * 0.97
                self.enter_exit_trade(symbol, position_name, current_signal, "ENTRY", current_price, "ENTRY")


    def enter_exit_trade(self, symbol, position_name, trade_type, action, price, reason):
        connector = DBConnector()
        conn = connector.get_connection()
        cursor = conn.cursor()

        # Entry means build a fresh poistion
        current_time = datetime.now()
        if action in "ENTRY":
            entry_position_sql = """
                        INSERT INTO POSITION_LISTS(POSITION_NAME, BROKER_NAME, STATUS, CREATED_BY, LAST_UPDATED_BY)
                        VALUES (:1, :2, :3, :4, :5)
            """
            position_name = f"{symbol}_{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
            cursor.execute(entry_position_sql, [position_name, self.broker_name, 'O', 'ADMIN','ADMIN'])
            conn.commit()

            # Log the trades
            entry_trade_sql = """
                INSERT INTO TRADE_LISTS (POSITION_NAME, TRADE_TYPE, SYMBOL, TRADE_TIME, ACTION, PRICE, REASON, CREATED_BY, LAST_UPDATED_BY)
                VALUES (:1, :2, :3, :4, :5, :6, :7, :8, :9)
            """
            
            cursor = conn.cursor()
            cursor.execute(entry_trade_sql, [position_name, trade_type, symbol, current_time, action, price, reason, "ADMIN", "ADMIN"])
            conn.commit()
            conn.close()
        else:
            close_postion_sql = """
               UPDATE POSITION_LISTS SET STATUS='C' WHERE POSITION_NAME = :1 
            """
            cursor = conn.cursor()
            cursor.execute(close_postion_sql, [position_name])
            conn.commit()

            cursor = conn.cursor()
            exit_trade_sql = """
                INSERT INTO TRADE_LISTS (POSITION_NAME, TRADE_TYPE, SYMBOL, TRADE_TIME, ACTION, PRICE, REASON, CREATED_BY, LAST_UPDATED_BY)                                                                                                                                               VALUES (:1, :2, :3, :4, :5, :6, :7, :8, :9)
            """
            cursor.execute(exit_trade_sql, [position_name, trade_type, symbol, current_time, action, price, reason, "ADMIN", "ADMIN"])        
            conn.commit()
            conn.close()

    def execute_forward_test(self):
        pass

if __name__ == "__main__":
    strategy = SuperTrendStrategy("")
    strategy.execute_back_test("2885")


