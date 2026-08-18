import asyncio

from core.scanner import scan_market


async def main():

    print("Подключаемся к Bybit...\n")

    market = await scan_market()

    print(f"Получено {len(market)} фьючерсов\n")

    print("Первые 20 монет:\n")

    for coin in market[:20]:

        print(
            f"{coin['symbol']:18}"
            f" Цена: {coin['price']:12.4f}"
            f" OI: {coin['oi']:15.2f}"
            f" Vol24h: {coin['volume24h']:15.2f}"
        )


asyncio.run(main())