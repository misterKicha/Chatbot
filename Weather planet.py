from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
import asyncio
import python_weather

bot = Bot(token="8113921154:AAHVcpadm6m816_hP8zeP-hoWE8CMJPmZjo")
dp = Dispatcher()


async def get_weather(city: str) -> str:
    """Функция для получения погоды"""
    try:
        async with python_weather.Client(unit=python_weather.IMPERIAL) as client:
            weather = await client.get(city)
            celsius = (weather.temperature - 32) / 1.8
            return (f"Погода в {city}:\n"
                    f"Температура: {round(celsius)}°C\n"
                    f"Скорость ветра: {weather.wind_speed} м/с\n"
                    f"Локация: {weather.location}")
    except Exception as e:
        return f"❌ Ошибка получения погоды для города {city}: {e}"


# Обработчик команды /start (новый синтаксис aiogram 3.x)
@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer("Привет! Я бот погоды. Напиши название города:")


# Обработчик текстовых сообщений (названия городов)
@dp.message()
async def handle_city(message: types.Message):
    city = message.text.strip()

    # Показываем что бот печатает
    await bot.send_chat_action(message.chat.id, "typing")

    # Получаем погоду
    weather_info = await get_weather(city)

    # Отправляем результат
    await message.answer(weather_info)


# ДОБАВЬТЕ ЭТУ ФУНКЦИЮ:
async def main():
    """Основная функция для запуска бота"""
    print("Бот запускается...")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())

# Fetch weather forecast for upcoming days.
# for daily in weather:
#   print(daily)
#
#   # Each daily forecast has their own hourly forecasts.
#   for hourly in daily:
#     print(f' --> {hourly!r}')