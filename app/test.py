from brokers.broker_factory import BrokerFactory
from engine.market_data import MarketDataModel

def main():
    print(f"Testing in test.py")

    try:
        # 1. Initialize the broker
        broker_factory = BrokerFactory(BrokerFactory.FIVE_PAISA)
        broker = broker_factory.get_broker()
        market_data_model = MarketDataModel(broker)
        #df = broker.download_and_save_scrips()
        market_data_model.fetch_load_nifty50_data("2885", 5)


        #df = broker.get_historical_data("RELIANCE")
        #print(f"Data Frame returned = {df}")
    except Exception as e:
        print(f"A critical error occurred: {e}")

if __name__ == "__main__":
    main()

