from core.market import get_market


async def scan_market():

    market = await get_market()

    return market