import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message

BOT_TOKEN = "Ваш токен"

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()  # обработчик входящих обновлений


@dp.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer(
        f"Привет, {message.from_user.full_name}! Я твой первый бот."
    )


@dp.message(Command("help"))
async def cmd_help(message: Message):
    await message.answer(
        "/start - приветствует\n"
        "/help - список команд\n"
        "/about - о боте"
    )


@dp.message(Command("about"))
async def cmd_about(message: Message):
    await message.answer("Я учебный бот на Python и aiogram.")


@dp.message(F.text.lower() == "группа")
async def say_group(message: Message):
    await message.answer("Твоя группа 73-1")


@dp.message(F.text.lower() == "пока")
async def bye(message: Message):
    await message.answer("Пока! До встречи ")


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())