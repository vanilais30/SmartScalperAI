import aiohttp
import asyncio

BASE_URL = "https://api.bybit.com"


async def get_symbols():
    url = f"{BASE_URL}/v5/market/instruments-info?category=linear"

    async with aiohttp.ClientSession() as session:
        async with session.get(url) as response:
            data = await response.json()

            symbols = []

            for coin in data["result"]["list"]:
                symbols.append(coin["symbol"])

            return symbols


async def main():
    symbols = await get_symbols()

    print(f"\nНайдено {len(symbols)} фьючерсов:\n")

    for symbol in symbols:
        print(symbol)


if __name__ == "__main__":
    asyncio.run(main())
    