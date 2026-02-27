import argparse

from bot.client import BinanceFuturesClient
from bot.validators import (
    validate_side,
    validate_order_type,
    validate_quantity,
)
from bot.orders import create_order_payload
from bot.logging_config import setup_logger


def main():
    parser = argparse.ArgumentParser(description="Binance Futures Trading Bot")

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", type=float, required=True)
    parser.add_argument("--price", type=float)
    parser.add_argument("--stop_price", type=float)

    args = parser.parse_args()

    logger = setup_logger()

    try:
        side = validate_side(args.side)
        order_type = validate_order_type(args.type)
        quantity = validate_quantity(args.quantity)

        payload = create_order_payload(
            args.symbol,
            side,
            order_type,
            quantity,
            args.price,
            args.stop_price,
        )

        print("\n📌 Order Request Summary:")
        print(payload)

        confirm = input("\nAre you sure you want to place this order? (yes/no): ").strip().lower()

        if confirm != "yes":
            print("❌ Order cancelled by user.")
            return

        client = BinanceFuturesClient(logger)
        response = client.place_order(**payload)

        print("\n✅ Order Response:")

        if "orderId" in response:
         print(f"Order ID: {response.get('orderId')}")
         print(f"Status: {response.get('status')}")
         print(f"Executed Qty: {response.get('executedQty')}")
         print(f"Avg Price: {response.get('avgPrice')}")

        elif "algoId" in response:
         print(f"Algo ID: {response.get('algoId')}")
         print(f"Algo Status: {response.get('algoStatus')}")
         print(f"Trigger Price: {response.get('triggerPrice')}")
         print(f"Limit Price: {response.get('price')}")

        else:
         print(response)

        print("\n🎉 Order placed successfully!")

    except Exception as e:
        print(f"\n❌ Failed to place order: {e}")

if __name__ == "__main__":
    main()