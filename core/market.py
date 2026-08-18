import aiohttp

BASE_URL = "https://api.bybit.com"


async def get_market():

    url = f"{BASE_URL}/v5/market/tickers?category=linear"

    async with aiohttp.ClientSession() as session:
        async with session.get(url) as response:

            data = await response.json()

    coins = []

    for coin in data["result"]["list"]:

        try:

            coins.append({
                "symbol": coin["symbol"],
                "price": float(coin["lastPrice"]),
                "oi": float(coin["openInterest"]),
                "volume24h": float(coin["volume24h"])
            })

        except:
            pass

    return coins