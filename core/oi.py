import aiohttp

BASE_URL = "https://api.bybit.com"


async def get_open_interest(symbol: str):
    url = (
        f"{BASE_URL}/v5/market/open-interest"
        f"?category=linear&symbol={symbol}&intervalTime=5min"
    )

    async with aiohttp.ClientSession() as session:
        async with session.get(url) as response:
            data = await response.json()

            return float(data["result"]["list"][0]["openInterest"])