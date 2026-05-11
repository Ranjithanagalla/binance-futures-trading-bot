import argparse
from bot.client import BinanceFuturesClient     
from bot.logging_config import setup_logging    

logger = setup_logging()

def main():
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Bot")
    parser.add_argument("--symbol", required=True, help="e.g. BTCUSDT")
    parser.add_argument("--side", required=True, choices=['BUY', 'SELL'])
    parser.add_argument("--type", required=True, choices=['MARKET', 'LIMIT'], dest="order_type")
    parser.add_argument("--quantity", required=True, type=float)
    parser.add_argument("--price", type=float, help="Required for LIMIT orders")

    args = parser.parse_args()
    bot = BinanceFuturesClient()

    logger.info(f"Attempting {args.order_type} {args.side} order for {args.symbol}")

    res, error = bot.place_order(args.symbol, args.side, args.order_type, args.quantity, args.price)

    if error:
        logger.error(f"Order Failed: {error}")
    else:
        logger.info(f"Order Success! ID: {res['orderId']} | Status: {res['status']} | AvgPrice: {res.get('avgPrice', 'N/A')}")
        print("\n--- Order Summary ---")
        print(f"ID: {res['orderId']}\nStatus: {res['status']}\nQty: {res['executedQty']}")

if __name__ == "__main__":
    main()
