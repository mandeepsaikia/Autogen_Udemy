import asyncio,time

async def make_coffee():
    print('Starting coffee brewing..')
    await asyncio.sleep(3)
    print('Coffee is brewed..')

async def make_tea():
    print('Starting tea making..')
    await asyncio.sleep(1)
    print('tea is made..')

async def main():
    print('Starting main fn..')
    start = time.time()
   # await make_coffee()
    await asyncio.gather(make_coffee(), make_tea())
    print('Printed something..')
    end = time.time()
    print(f'Completing main fn in {end-start:.2f} seconds')


asyncio.run(main())