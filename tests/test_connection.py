from bot.client import client


account_info = client.futures_account_balance()

for asset in account_info:
    if asset["asset"] == "USDT":
        print(asset)