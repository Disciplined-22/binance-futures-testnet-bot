import argparse
import sys

from binance.exceptions import BinanceAPIException
from requests.exceptions import RequestException
from bot.client import get_binance_client
from bot.orders import OrderManager
from bot.validators import validate_order_input, validate_symbol
from bot.logging_config import setup_logging

def main():
    logger = setup_logging()
    
    #  get  params form cli agrs 
    parser = argparse.ArgumentParser(description="Binance Futures Bot")
    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"])
    parser.add_argument("--type", required=True, choices=["MARKET", "LIMIT"])
    parser.add_argument("--qty", required=True, type=float)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()

    # Step 1: Validation
    #  validate for symbol 
    sym_ok, sym_err = validate_symbol(args.symbol)
    if not sym_ok:
        print(f"❌ {sym_err}")
        sys.exit(1)

    input_ok, input_err = validate_order_input(args.type, args.price)
    if not input_ok:
        print(f"❌ {input_err}")
        sys.exit(1)

    # Step 2: Execution
    try:
        client = get_binance_client()
        manager = OrderManager(client, logger)
        
        print(f"\n--- Requesting {args.type} {args.side} ---")
        res = manager.place_futures_order(args.symbol, args.side, args.type, args.qty, args.price)
        
        print("✅ Order Successful")
        print(f"ID: {res['orderId']} | Status: {res['status']} | AvgPrice: {res.get('avgPrice', 'N/A')}")
        
    except BinanceAPIException as e:
        logger.error("Binance API Error: %s", e.message)
        print(f"\n❌ Execution Failed: {e}")
    except RequestException as e:
        logger.error("Network Error: %s", str(e))
        print(f"\n❌ Execution Failed: {e}")
    except Exception as e:
        logger.error("Unexpected Error: %s", str(e))
        print(f"\n❌ Execution Failed: {e}")

if __name__ == "__main__":
    main()
