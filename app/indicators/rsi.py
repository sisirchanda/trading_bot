import pandas_ta as ta
from .indicator import IndicatorBase

class RSIIndicator(IndicatorBase):
    def __init__(self, period=14, upper=70, lower=30):
        self.period = period
        self.upper = upper
        self.lower = lower

    def calculate(self, df):
        df['rsi'] = ta.rsi(df['close'], length=self.period)
        df['signal'] = 0
        df.loc[df['rsi'] > self.upper, 'signal'] = -1  # Sell (Overbought)
        df.loc[df['rsi'] < self.lower, 'signal'] = 1   # Buy (Oversold)
        return df
