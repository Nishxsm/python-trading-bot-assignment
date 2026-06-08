from bot.orders import get_order


order = get_order(
    symbol="BTCUSDT",
    order_id=14498088952  # use your latest order id
)
print(order)