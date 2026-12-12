from aiogram.types import KeyboardButton, ReplyKeyboardMarkup

def day_menu(timers):
    row = []
    for timer in timers:
        row.append(KeyboardButton(text=f"{timer} s"))
    rows = []
    if row:
        rows.append(row)
    rows.append([KeyboardButton(text="back")])
    return ReplyKeyboardMarkup(keyboard=rows, resize_keyboard=True)

print(day_menu([30, 60, 90]))
print(day_menu([]))