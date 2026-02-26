
import asyncio
from aiogram import Bot,Dispatcher
from aiogram.filters import Command
from aiogram.types import Message

TOKEN = "8674075566:AAFvlmrT7sLkMSRuICv4fI7sGfMSDr2pMG4"

bot = Bot(TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def start(message: Message):
    await message.answer("Assalomu Alaykum")

@dp.message(Command("help"))
async def abc(message: Message):
    await message.answer("Bu bot Abdulloh ismli Mars IT studenti tomonidan yaratilgan")

async def main():
    await dp.start_polling(bot)
if __name__ == "__main__":
    asyncio.run(main())