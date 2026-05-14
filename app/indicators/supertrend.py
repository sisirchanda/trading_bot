import pandas_ta as ta
from .indicator import IndicatorBase
import pandas as pd

class SuperTrendIndicator(IndicatorBase):
    
    def __init__(self, period=20, multiplier=2):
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

        m_str   = str(self.multiplier)
        dir_col = f"SUPERTd_{self.period}_{m_str}"
        
        # 1 → BUY (uptrend),  -1 → SELL (downtrend)
        df["signal"] = df[dir_col].map({1: "BUY", -1: "SELL"}).fillna("")
        return df

