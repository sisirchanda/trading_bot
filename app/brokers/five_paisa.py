import os
import time
import pandas as pd
import pyotp
from py5paisa import FivePaisaClient
from datetime import datetime
from .broker import Broker
from dotenv import load_dotenv
import re



#load_dotenv()

class FivePaisaBroker(Broker):

    def __init__(self, config):

        print(f"Within Five = {config}")

        if config is None:
            raise ValueError(f"Config Object in FivePaisaBroker is None")
        self.config = config
        self.cred = {
            "APP_NAME": config.get("APP_NAME").strip(),
            "APP_SOURCE": "WEB", 
            "USER_ID": config.get("USER_ID").strip(),
            "PASSWORD": config.get("PASSWORD").strip(),
            "USER_KEY": config.get("USER_KEY").strip(),
            "ENCRYPTION_KEY": config.get("ENCRYPTION_KEY").strip()
        }
        self._scrip_cache = None
        self.client = FivePaisaClient(cred=self.cred)
        self.__login(config)
        

    def __login(self, config):
        print(f"Within __login")
        try:
            phone = config.get("PHONE").strip()
            pin = config.get("PIN").strip()
            totp_secret = config.get("TOTP_SECRET").strip().replace(" ", "").upper()
            
            totp = pyotp.TOTP(totp_secret)
            curr_otp = totp.now()

            # This method triggers the full handshake: RequestToken -> AccessToken.
            self.client.get_totp_session(phone, curr_otp, pin)
            
            if self.client.access_token:
                print("Status: Authentication Successful")
                return True
            return False
        except Exception as e:
            print(f"Login failed: {e}")
            return False

    def get_ltp(self, symbol):
        """
        Uniform return for Last Traded Price.
        """
        req_list = [{"Exch": "N", "ExchType": "C", "Symbol": symbol}]
        try:
            response = self.client.fetch_market_feed(req_list)
            if response and 'Data' in response:
                # 5paisa returns LTP inside the 'LastRate' key.
                return response['Data'][0].get('LastRate')
            return None
        except Exception as e:
            print(f"LTP Fetch Error: {e}")
            return None

    def get_expiry(self, exchange: str, symbol: str):
        try:
            response = self.client.get_expiry(exchange, symbol)
            print(f"Get Expiry Reponse={response}")
        except Exception as e:
            print(f"GET EXPIRY ERROR: {e}")
            return None

    def get_option_chain(self, symbol, expiry_date="2026-05-26"):
        
        cols = ['strike_price', 'type', 'ltp', 'oi', 'change']
        try:
            # Convert YYYY-MM-DD to Unix integer timestamp.
            dt_obj = datetime.strptime(expiry_date, "%Y-%m-%d")
            expiry_timestamp = int(dt_obj.timestamp() * 1000)

            expiry_res = self.client.get_expiry("N", symbol)

            if not expiry_res or 'Expiry' not in expiry_res:
                return pd.DataFrame(columns=cols)

            raw_expiry_str = expiry_res['Expiry'][0]['ExpiryDate']
            expiry_ms = self.__parse_5paisa_date(raw_expiry_str)

            print(f"DEBUG: Using Expiry MS: {expiry_ms} for {symbol}")

            # API requires: Exchange, Symbol, and Integer Expiry.
            response = self.client.get_option_chain("N", symbol, expiry_ms)

            print(f"DEBUG: Raw Response = {response}")

            if not response or 'Options' not in response or not response['Options']:
                return pd.DataFrame(columns=cols)

            df = pd.DataFrame(response['Options'])

            print(f"DEBUG: Options = {df}")

            mapping = {
                'StrikePrice': 'strike_price',
                'CPType': 'type',
                'LastRate': 'ltp',
                'OpenInterest': 'oi',
                'NetChange': 'change'
            }
            df = df.rename(columns=mapping)
            available_cols = [c for c in cols if c in df.columns]

            return df[available_cols]
                
        except Exception as e:
            print(f"Option Chain Error: {e}")
            return pd.DataFrame(columns=['strike_price', 'type', 'ltp', 'oi', 'change'])

    def __parse_5paisa_date(self, expiry_date_str):
        
        # This regex looks for digits inside the parentheses before the '+' sign
        match = re.search(r"\((\d+)[+-]", expiry_date_str)
        return int(match.group(1)) if match else None

    def place_order(self, symbol, qty, side, price=0):
        
        params = {
            "Exchange": "N",
            "ExchangeType": "D", # Derivatives for Options
            "Symbol": symbol,
            "Qty": qty,
            "OrderType": side,
            "Price": price,
            "AtMarket": "Y" if price == 0 else "N"
        }
        return self.client.place_order(**params)

    def close_position(self, symbol, qty):
        
        return self.client.squareoff_all()

    def download_and_save_scrips(self):
        try:
            print("Fetching scrip master from 5paisa...")
            scrips_df = self.client.get_scrips()
        except Exception as e:
            print(f"An error occurred while saving scrips: {e}")

    def get_historical_data(self, symbol, from_date=None, to_date=None):
        
        interval = self.config.get("HISTORICAL_INTERVAL", "5m")
        days = self.config.get("LOOKBACK_DAYS", 30)
        #code     = self.get_scrip_code(symbol)
        to_date = to_date or datetime.now().strftime('%Y-%m-%d')
        from_date = from_date or (datetime.now() - pd.Timedelta(days=days)).strftime('%Y-%m-%d')

        standard_cols = ['datetime', 'open', 'high', 'low', 'close', 'volume']

        try:
            print(f"parameters passed to 5paisa historical_data: Exch=N, ExchangeSegment=C, ScripCode=2885, interval={interval}, From={from_date}, To={to_date}")
            df = self.client.historical_data("N", "C", 2885, interval, from_date, to_date)

            if df is not None and not df.empty:
                df = df.rename(columns={
                    'Datetime': 'datetime',
                    'Open': 'open',
                    'High': 'high',
                    'Low': 'low',
                    'Close': 'close',
                    'Volume': 'volume'
                })
                df['datetime'] = pd.to_datetime(df['datetime'])
                df = df.sort_values('datetime').reset_index(drop=True)
                return df[standard_cols]
            return pd.DataFrame(columns=standard_cols)
        except Exception as e:
            print(f"Historical Data Error for {symbol}: {e}")
            return pd.DataFrame(columns=standard_cols)

    def get_scrip_code(self, symbol: str, exchange="N", exch_type="C") -> int:
        
        if self._scrip_cache is None:
            try:
                print(f"Initializing scrip cache for {symbol}...")
                self._scrip_cache = self.client.get_scrips()
            except Exception as e:
                raise ValueError(f"Error while calling FivePaisaBroker.get_scrips()")
        scrips = self._scrip_cache
        query_str = f'Exch == "{exchange}" & ExchType == "{exch_type}" & Name == "{symbol}"'

        try:
            result = self._scrip_cache.query(query_str)
            if not result.empty:
                return int(result.iloc[0]['ScripCode'])
            return None
        except Exception as e:
            print(f"Query Error: {e}")
            return None

