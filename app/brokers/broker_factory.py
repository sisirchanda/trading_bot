from .five_paisa import FivePaisaBroker
import sys
import os
parent_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.append(parent_dir)
from util.util import Util


class BrokerFactory:

    FIVE_PAISA = "FIVE_PAISA"
    ZERODHA = "ZERODHA"

    def __init__(self, brokerName: str):
        self.brokerName = brokerName
        self.broker_list = {}

    def get_broker(self):
   
        util = Util()
        full_config = util.load_config()
        if self.brokerName in BrokerFactory.FIVE_PAISA:
            if BrokerFactory.FIVE_PAISA in self.broker_list:
                return self.broker_list.get(BrokerFactory.FIVE_PAISA)
            fp_settings = full_config.get("five_paisa")
            broker = FivePaisaBroker(fp_settings)
            self.broker_list[BrokerFactory.FIVE_PAISA] = broker
            return broker
        elif self.brokerName in BrokerFactory.ZERODHA:
            pass
        else:
            raise ValueError(f"Only {BrokerFactory.FIVE_PAISA}, {BrokerFactory.ZERODHA} brokers are supported")


