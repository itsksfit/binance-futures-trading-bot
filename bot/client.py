from binance.client import Client
from binance.exceptions import BinanceAPIException
from dotenv import load_dotenv
import os
import logging

load_dotenv()


class BinanceFuturesClient:
    def __init__(self, logger: logging.Logger):
        self.logger = logger

        self.api_key = os.getenv("BINANCE_API_KEY")
        self.api_secret = os.getenv("BINANCE_API_SECRET")

        self.client = Client(self.api_key, self.api_secret, testnet=True)
        self.client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

    def place_order(self, **kwargs):
        try:
            self.logger.info(f"Sending order: {kwargs}")
            response = self.client.futures_create_order(**kwargs)
            self.logger.info(f"Response: {response}")
            return response

        except BinanceAPIException as e:
            self.logger.error(f"Binance API Error: {e}")
            raise

        except Exception as e:
            self.logger.error(f"Unexpected Error: {e}")
            raise