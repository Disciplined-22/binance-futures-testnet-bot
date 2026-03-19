from binance.exceptions import BinanceAPIException

class OrderManager:
    def __init__(self, client, logger):
        self.client = client
        self.logger = logger

    def place_futures_order(self, symbol, side, order_type, quantity, price=None):
        try:
            params = {
                "symbol": symbol.upper(),
                "side": side.upper(),
                "type": order_type.upper(),
                "quantity": quantity
            }
            
            if order_type.upper() == "LIMIT":
                params["price"] = str(price)
                params["timeInForce"] = "GTC"

            self.logger.info(f"Dispatching Order: {params}")
            response = self.client.futures_create_order(**params)
            self.logger.info(f"Order Response: {response}")
            return response
            
        except BinanceAPIException as e:
            self.logger.error(f"Binance API Error: {e.message}")
            raise e