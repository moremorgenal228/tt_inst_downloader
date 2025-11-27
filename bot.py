import asyncio
import logging
from aiogram import Bot, Dispatcher, F, types
from config import BOT_TOKEN, REQUIRED_CHANNELS
from downloader import download_instagram, download_tiktok

logging.basicConfig(level=logging.INFO)

bot = Bot(token=BOT_TOKEN, parse_mode="HTML")
dp = Dispatcher()

async def check_subscriptions(user_id: int) -> bool:
    for channel in REQUIRED_CHANNELS:
        try:
            member = await bot.get_chat_member(channel, user_id)
            if member.status not in ["member", "creator", "administrator"]:
                return False
        except:
            return False
    return True

@dp.message(F.text)
async def process_message(message: types.Message):
    url = message.text.strip()

    if not await check_subscriptions(message.from_user.id):
        channels = "\n".join(REQUIRED_CHANNELS)
        await message.answer(
            f"Чтобы пользоваться ботом, подпишись на каналы:\n\n{channels}\n\nПосле подписки — отправь ссылку снова ❤️"
        )
        return

    if "instagram.com" in url:
        await message.answer("Скачиваю видео из Instagram… 🔄")
        file = await download_instagram(url)
    elif "tiktok.com" in url:
        await message.answer("Скачиваю видео из TikTok… 🔄")
        file = await download_tiktok(url)
    else:
        await message.answer("Отправь ссылку на Instagram или TikTok 📎")
        return

    if not file:
        await message.answer("Не удалось скачать видео. Попробуй другую ссылку 😕")
        return

    await message.answer_video(video=open(file, "rb"))
    file.unlink(missing_ok=True)

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
