import argparse
import sys
from bot.client import get_futures_client
from bot.orders import place_futures_order
from bot.logging_config import setup_logging

def main():
    setup_logging()
    
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Simplified Trading Bot CLI")
    parser.add_argument("--symbol", required=True, help="e.g. BTCUSDT")
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"], help="BUY or SELL")
    parser.add_argument("--type", required=True, choices=["MARKET", "LIMIT"], help="MARKET or LIMIT")
    parser.add_argument("--quantity", required=True, type=float, help="Order quantity")
    parser.add_argument("--price", type=float, help="Target price (Mandatory if order type is LIMIT)")

    args = parser.parse_args()

    # Basic logical CLI validation
    if args.type == "LIMIT" and not args.price:
        print("❌ Error: --price is strictly required when using LIMIT orders.")
        sys.exit(1)

    try:
        client = get_futures_client()
    except Exception as e:
        print(f"❌ Initialization Error: {e}")
        sys.exit(1)

    print("\n--- Sending Order Request Summary ---")
    print(f"Symbol: {args.symbol} | Side: {args.side} | Type: {args.type} | Qty: {args.quantity} | Price: {args.price or 'N/A'}")
    
    result = place_futures_order(client, args.symbol, args.side, args.type, args.quantity, args.price)

    print("\n--- Order Response Details ---")
    if result["success"]:
        data = result["data"]
        print("✅ Status: SUCCESS")
        print(f"OrderId: {data.get('orderId')}")
        print(f"Status Field: {data.get('status')}")
        print(f"Executed Qty: {data.get('executedQty')}")
        print(f"Avg Price: {data.get('avgPrice', 'N/A')}")
    else:
        print("❌ Status: FAILED")
        print(f"Reason: {result['error']}")

if __name__ == "__main__":
    main()