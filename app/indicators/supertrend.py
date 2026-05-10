import pandas_ta as ta
from .indicator import IndicatorBase

class SuperTrendIndicator(IndicatorBase):
    
    def __init__(self, period=7, multiplier=3):
        self.period = period
        self.multiplier = multiplier

    def calculate(self, df):
        # Calculate SuperTrend using pandas_ta

        df = df.copy()
        
        st_df = ta.supertrend(
            high       = df["high"],
            low        = df["low"],
            close      = df["close"],
            length     = self.period,
            multiplier = self.multiplier,
        )

        df = pd.concat([df, st_df], axis=1)

        # Direction column name built by pandas_ta

        m_str   = str(float(multiplier))
        dir_col = f"SUPERTd_{period}_{m_str}"
        
        # 1 → BUY (uptrend),  -1 → SELL (downtrend)
        df["signal"] = df[dir_col].map({1: "BUY", -1: "SELL"}).fillna("")
        return df

