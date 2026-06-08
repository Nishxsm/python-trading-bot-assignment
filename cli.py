import argparse
import time

from bot.orders import (
    place_market_order,
    place_limit_order,
    get_order
)

from bot.validators import (
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_limit_price
)


def main():
    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", required=True, type=float)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()

    try:
        # Validation
        validate_side(args.side)
        validate_order_type(args.type)
        validate_quantity(args.quantity)
        validate_limit_price(args.type, args.price)

        print("\n===== ORDER REQUEST =====")
        print(f"Symbol   : {args.symbol}")
        print(f"Side     : {args.side}")
        print(f"Type     : {args.type}")
        print(f"Quantity : {args.quantity}")

        if args.price is not None:
            print(f"Price    : {args.price}")

        # Place order
        if args.type.upper() == "MARKET":

            response = place_market_order(
                args.symbol,
                args.side,
                args.quantity
            )

        else:

            response = place_limit_order(
                args.symbol,
                args.side,
                args.quantity,
                args.price
            )

        print("\n===== INITIAL RESPONSE =====")
        print("Order ID :", response["orderId"])
        print("Status   :", response["status"])

        # Fetch latest order details
        try:
            time.sleep(1)

            order = get_order(
                args.symbol,
                response["orderId"]
            )

            print("\n===== FINAL ORDER DETAILS =====")
            print("Final Status :", order.get("status"))
            print("Executed Qty :", order.get("executedQty"))

            avg_price = order.get("avgPrice")
            if avg_price:
                print("Avg Price    :", avg_price)

        except Exception:
            pass

        print("\nSUCCESS")

    except Exception as e:
        print("\nFAILED")
        print(str(e))


if __name__ == "__main__":
    main()