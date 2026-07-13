import asyncio


async def client():

    print("Client started")

    while True:
        await asyncio.sleep(1)
