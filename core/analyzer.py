import asyncio

from core.scanner import get_all_coins


async def scan():

    print("Получаем первый снимок рынка...")

    first = await get_all_coins()

    first_dict = {}

    for coin in first:
        first_dict[coin["symbol"]] = coin

    print("Ждем 5 секунд...\n")

    await asyncio.sleep(5)

    print("Получаем второй снимок рынка...\n")

    second = await get_all_coins()

    result = []

    for coin in second:

        symbol = coin["symbol"]

        if symbol not in first_dict:
            continue

        old = first_dict[symbol]

        price_percent = (
            (coin["price"] - old["price"])
            / old["price"]
        ) * 100

        oi_percent = (
            (coin["oi"] - old["oi"])
            / old["oi"]
        ) * 100

        volume_percent = (
            (coin["volume24h"] - old["volume24h"])
            / old["volume24h"]
        ) * 100

        result.append({
            "symbol": symbol,
            "price": price_percent,
            "oi": oi_percent,
            "volume": volume_percent
        })

    return result