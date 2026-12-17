import asyncio
import os
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import Message, KeyboardButton, ReplyKeyboardMarkup, InlineKeyboardButton, InlineKeyboardMarkup, CallbackQuery
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
from dotenv import load_dotenv
from workouts import show_day, workouts

load_dotenv()
token = os.getenv("BOT_TOKEN")

dp = Dispatcher()

def main_menu():
    kb = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="day 1"), KeyboardButton(text="day 2"), KeyboardButton(text="day 3")],
            [KeyboardButton(text="timers"), KeyboardButton(text="treadmill"), KeyboardButton(text="exercises")],
            [KeyboardButton(text="settings")],
        ],
        resize_keyboard=True,
        )
    return kb

def day_menu(timers):
    row = []
    for timer in timers:
        row.append(KeyboardButton(text=f"{timer} s"))
    rows = []
    if row:
        rows.append(row)
    rows.append([KeyboardButton(text="back")])
    return ReplyKeyboardMarkup(keyboard=rows, resize_keyboard=True)

def timers_text(timers):
    if not timers:
        return "No timers yet."
    text = "Timers:\n"
    for number, timer in enumerate(timers, start=1):
        text += f"{number} - {timer}\n"
    return text

def timers_menu():
    kb = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="add timer"), KeyboardButton(text="delete timer"), KeyboardButton(text="my timers")],
            [KeyboardButton(text="back")],
        ],
        resize_keyboard=True,
        )
    return kb

def checklist_buttons(day_key, done):
    rows = []
    for number, item in enumerate(workouts[day_key]):
        mark = "✅ " if number in done else ""
        rows.append([InlineKeyboardButton(text=f"{mark}{item}", callback_data=f"got:{day_key}:{number}")])
    return InlineKeyboardMarkup(inline_keyboard=rows)

def treadmill_menu():
    kb = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="add walk"), KeyboardButton(text="history")],
            [KeyboardButton(text="back")],
        ],
        resize_keyboard=True,
    )
    return kb

user_timers = {}

got_marks = {}

day_keys = {
    "day 1": "day1",
    "day 2": "day2",
    "day 3": "day3"
}

          
@dp.message(CommandStart())
async def start(message: Message) -> None:
    kb = main_menu()
    await message.answer("Menu:", reply_markup=kb)

@dp.message(F.text.in_({"day 1", "day 2", "day 3"}))
async def show_workout(message: Message) -> None:
    key = day_keys[message.text]
    timers = user_timers.get(message.from_user.id, [])
    marks_key = f"{message.from_user.id}:{key}"
    marks = got_marks.get(marks_key, set())
    await message.answer(f"Workouts for {key}:", reply_markup=checklist_buttons(key, marks))
    await message.answer("Timers:", reply_markup=day_menu(timers))

@dp.callback_query(F.data.startswith("got:"))
async def button_pressed(callback: CallbackQuery) -> None:
    parts = callback.data.split(":")
    day_key = parts[1]
    number = int(parts[2])

    key = f"{callback.from_user.id}:{day_key}"
    if key not in got_marks:
        got_marks[key] = set()

    if number in got_marks[key]:
        got_marks[key].discard(number)
    else:
        got_marks[key].add(number)

    new_kb = checklist_buttons(day_key, got_marks[key])
    await callback.message.edit_reply_markup(reply_markup=new_kb)
    await callback.answer()

@dp.message(F.text.endswith(" s"))
async def set_timer(message: Message) -> None:
    seconds = int(message.text.split()[0])
    await message.answer(f"Timer started for {seconds} seconds.")
    await asyncio.sleep(seconds)
    await message.answer("Time is up!")

@dp.message(F.text == "timers")
async def timers(message: Message) -> None:
    kb = timers_menu()
    await message.answer("Timers:", reply_markup=kb)

@dp.message(F.text == "back")
async def back(message: Message) -> None:
    kb = main_menu()
    await message.answer("Menu:", reply_markup=kb)

class AddTimer(StatesGroup):
    waiting_seconds = State()

@dp.message(F.text == "add timer")
async def add_timer(message: Message, state: FSMContext) -> None:
    await message.answer("Enter the number of seconds for the timer:")
    await state.set_state(AddTimer.waiting_seconds)

@dp.message(AddTimer.waiting_seconds)
async def got_timer(message: Message, state: FSMContext) -> None:
    if not message.text.isdigit():
        await message.answer("enter a number")
        return
    if message.from_user.id not in user_timers:
        user_timers[message.from_user.id] = []
    user_timers[message.from_user.id].append(int(message.text))
    await message.answer(f"Added timer for {message.text} seconds.", reply_markup=timers_menu())
    await state.clear()

@dp.message(F.text == "my timers")
async def my_timers(message: Message) -> None:
    timers = user_timers.get(message.from_user.id, [])
    await message.answer(timers_text(timers), reply_markup=timers_menu())

class DeleteTimer(StatesGroup):
    waiting_timer_number = State()
 
@dp.message(F.text == "delete timer")
async def delete_timer(message: Message, state: FSMContext) -> None:
    timers = user_timers.get(message.from_user.id, [])
    if not timers:
        await message.answer("No timers yet.", reply_markup=timers_menu())
        return
    await message.answer(timers_text(timers) + "\nWhich number to cancel?", reply_markup=timers_menu())
    await state.set_state(DeleteTimer.waiting_timer_number)

@dp.message(DeleteTimer.waiting_timer_number)
async def got_timer_number(message: Message, state: FSMContext) -> None:
    if not message.text.isdigit():
        await message.answer("enter a number")
        return
    timers = user_timers.get(message.from_user.id, [])
    timer_number = int(message.text)
    if timer_number < 1 or timer_number > len(timers):
        await message.answer("Invalid number.", reply_markup=timers_menu())
        return
    timers.pop(timer_number - 1)
    await message.answer("Deleted", reply_markup=timers_menu())
    await state.clear()

@dp.message(F.text == "treadmill")
async def treadmills(message: Message) -> None:
    await message.answer("Treadmills:", reply_markup=treadmill_menu())


async def main() -> None:
    if not token:
        raise ValueError("Не найден BOT_TOKEN в .env")
    bot = Bot(token=token)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())