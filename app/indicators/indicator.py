from abc import ABC, abstractmethod
import pandas as pd

class IndicatorBase(ABC):

    @abstractmethod
    def calculate(self, df: pd.DataFrame) -> pd.DataFrame:
        """Must return a dataframe with a 'signal' column (1 for Buy, -1 for Sell, 0 for Neutral)"""
        pass
