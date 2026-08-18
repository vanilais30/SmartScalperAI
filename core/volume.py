import aiohttp

BASE_URL = "https://api.bybit.com"


async def get_volume(symbol: str):
    url = (
        f"{BASE_URL}/v5/market/tickers"
        f"?category=linear&symbol={symbol}"
    )

    async with aiohttp.ClientSession() as session:
        async with session.get(url) as response:
            data = await response.json()

            return float(data["result"]["list"][0]["volume24h"])