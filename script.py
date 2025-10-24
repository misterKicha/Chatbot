import python_weather
import asyncio
import os

async def main() -> None:
    async with python_weather.Client(unit=python_weather.IMPERIAL, locale = "ru-RU") as client:

        weather = await client.get('Москва')

        celsius = (weather.temperature - 32) / 1.8

        print(str(round (celsius)) + "°")


if __name__ == '__main__':

    if os.name == 'nt':
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

    asyncio.run(main())