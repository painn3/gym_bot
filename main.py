import asyncio
import os
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message, KeyboardButton, ReplyKeyboardMarkup
from dotenv import load_dotenv
from workouts import show_day

load_dotenv()
token = os.getenv("BOT_TOKEN")

dp = Dispatcher()


@dp.message(CommandStart())
async def start(message: Message) -> None:
    kb = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="day 1"), KeyboardButton(text="day 2"), KeyboardButton(text="day 3")],
            [KeyboardButton(text="timers"), KeyboardButton(text="treadmill"), KeyboardButton(text="exercises")],
            [KeyboardButton(text="settings")],
        ],
        resize_keyboard=True,
    )
    await message.answer("Привет! Я твой gym-бот. Готов помогать с тренировками.", reply_markup=kb)


async def main() -> None:
    if not token:
        raise ValueError("Не найден BOT_TOKEN в .env")
    bot = Bot(token=token)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())