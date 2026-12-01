import asyncio
import os
from pathlib import Path

from aiogram import Bot, Dispatcher, types
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent / ".env", override=True)
dp = Dispatcher()


@dp.message()
async def echo(message: types.Message) -> None:
    if message.text:
        await message.answer(message.text)


async def main() -> None:
    bot = Bot(token=os.environ["BOT_TOKEN"])
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())