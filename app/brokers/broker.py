from abc import ABC, abstractmethod

class Broker(ABC):

    '''
    @abstractmethod
    def get_ltp(self, symbol): 
        pass

    @abstractmethod
    def place_order(self, symbol, qty, side): 
        pass

    @abstractmethod
    def close_position(self, symbol, qty): 
        pass

    @abstractmethod
    def get_historical_data(self, symbol, interval): 
        pass
    '''
    @abstractmethod
    def get_option_chain(self, symbol): 
        pass

    @abstractmethod
    def get_expiry(self, exchange: str, symbol: str):
        pass

    @abstractmethod
    def get_ltp(self, symbol, exchange): 
        pass
