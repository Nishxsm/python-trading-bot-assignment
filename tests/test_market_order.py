from bot.orders import place_market_order
import json


response = place_market_order(
    symbol="BTCUSDT",
    side="BUY",
    quantity=0.001
)
print(json.dumps(response, indent=4))