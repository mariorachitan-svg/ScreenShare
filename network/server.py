import asyncio


async def server():

    print("Server started")

    while True:
        await asyncio.sleep(1)
