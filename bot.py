import asyncio
import logging
from datetime import datetime, timedelta
from aiogram import Bot, Dispatcher, F, types
from aiogram.filters import CommandStart
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

# Включаем логирование, чтобы видеть ошибки в консоли
logging.basicConfig(level=logging.INFO)

bot = Bot(token="9012074886:AAHECIsldiJBn2HRInOa1gSIDfKTt9eeFPw")


bot = Bot(token="9012074886:AAHECIsldiJBn2HRInOa1gSIDfKTt9eeFPw")



dp = Dispatcher()

# Словарь с расписанием (0 - Понедельник, 6 - Воскресенье)
SCHEDULE = {
    0: "📅 **Понедельник**\n1. Разговоры о важном (8:30)\n2. Алгебра (9:25)\n3. Русский язык (10:25)\n4. Физика (11:25)\n5. История (12:20)",
    1: "📅 **Вторник**\n1. Геометрия (8:30)\n2. Литература (9:25)\n3. Английский язык (10:25)\n4. Физкультура (11:25)\n5. Биология (12:20)",
    2: "📅 **Среда**\n1. Химия (8:30)\n2. Информатика (9:25)\n3. Обществознание (10:25)\n4. География (11:25)\n5. Русский язык (12:20)",
    3: "📅 **Четверг**\n1. Алгебра (8:30)\n2. Физика (9:25)\n3. Английский язык (10:25)\n4. Литература (11:25)\n5. ОБЖ (12:20)",
    4: "📅 **Пятница**\n1. Геометрия (8:30)\n2. История (9:25)\n3. Физкультура (10:25)\n4. Информатика (11:25)\n5. Классный час (12:20)",
    5: "🎉 **Суббота**\nУроков нет, выходной!",
    6: "🎉 **Воскресенье**\nУроков нет, выходной!"
}

BELLS = (
    "🔔 **Расписание звонков:**\n"
    "1 урок: 08:30 – 09:15\n"
    "2 урок: 09:25 – 10:10\n"
    "3 урок: 10:25 – 11:10\n"
    "4 урок: 11:25 – 12:10\n"
    "5 урок: 12:20 – 13:05\n"
    "6 урок: 13:15 – 14:00"
)

# Создаём удобную клавиатуру с кнопками
def get_main_keyboard():
    keyboard = [
        [KeyboardButton(text="📌 Сегодня"), KeyboardButton(text="⏭ Завтра")],
        [KeyboardButton(text="Пн"), KeyboardButton(text="Вт"), KeyboardButton(text="Ср"), KeyboardButton(text="Чт"), KeyboardButton(text="Пт")],
        [KeyboardButton(text="🔔 Звонки")]
    ]
    return ReplyKeyboardMarkup(keyboard=keyboard, resize_keyboard=True)

# Обработка команды /start
@dp.message(CommandStart())
async def cmd_start(message: types.Message):
    await message.answer(
        "Привет! Я бот со школьным расписанием. Выбери нужный день на клавиатуре ниже:",
        reply_markup=get_main_keyboard()
    )

# Обработка кнопки "Сегодня"
@dp.message(F.text == "📌 Сегодня")
async def today_schedule(message: types.Message):
    day_index = datetime.now().weekday()
    await message.answer(SCHEDULE[day_index], parse_mode="Markdown")

# Обработка кнопки "Завтра"
@dp.message(F.text == "⏭ Завтра")
async def tomorrow_schedule(message: types.Message):
    tomorrow_index = (datetime.now() + timedelta(days=1)).weekday()
    await message.answer(SCHEDULE[tomorrow_index], parse_mode="Markdown")

# Обработка кнопки "Звонки"
@dp.message(F.text == "🔔 Звонки")
async def bells_schedule(message: types.Message):
    await message.answer(BELLS, parse_mode="Markdown")

# Обработка дней недели
@dp.message(F.text.in_(["Пн", "Вт", "Ср", "Чт", "Пт"]))
async def day_schedule(message: types.Message):
    days_map = {"Пн": 0, "Вт": 1, "Ср": 2, "Чт": 3, "Пт": 4}
    day_index = days_map[message.text]
    await message.answer(SCHEDULE[day_index], parse_mode="Markdown")

# Запуск бота
async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
