from bot.client import client
from bot.logging_config import logger


def place_market_order(symbol, side, quantity):
    try:
        logger.info(
            f"MARKET ORDER REQUEST | Symbol={symbol} Side={side} Quantity={quantity}"
        )

        response = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity
        )

        logger.info(f"MARKET ORDER RESPONSE | {response}")

        return response

    except Exception as e:
        logger.error(f"MARKET ORDER ERROR | {str(e)}")
        raise


def place_limit_order(symbol, side, quantity, price):
    try:
        logger.info(
            f"LIMIT ORDER REQUEST | Symbol={symbol} Side={side} Quantity={quantity} Price={price}"
        )

        response = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            quantity=quantity,
            price=price,
            timeInForce="GTC"
        )

        logger.info(f"LIMIT ORDER RESPONSE | {response}")

        return response

    except Exception as e:
        logger.error(f"LIMIT ORDER ERROR | {str(e)}")
        raise

def get_order(symbol, order_id):
    return client.futures_get_order(
        symbol=symbol,
        orderId=order_id
    )