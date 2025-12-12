import os, asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, CallbackQuery
from aiogram.utils.keyboard import InlineKeyboardBuilder

BOT_TOKEN = os.getenv("BOT_TOKEN")
CHANNEL = "@petrov_brand"
WEBAPP_URL = "https://петров.online/test/"
ALLOWED = {"member", "administrator", "creator"}

bot = Bot(BOT_TOKEN)
dp = Dispatcher()

async def is_subscribed(user_id: int) -> bool:
    try:
        m = await bot.get_chat_member(CHANNEL, user_id)
        return m.status in ALLOWED
    except Exception:
        return False

def kb_sub():
    kb = InlineKeyboardBuilder()
    kb.button(text="🔔 Подписаться", url="https://t.me/petrov_brand")
    kb.button(text="✅ Проверить подписку", callback_data="check")
    kb.adjust(1)
    return kb.as_markup()

def kb_app():
    kb = InlineKeyboardBuilder()
    kb.button(text="🚀 Открыть приложение", web_app={"url": WEBAPP_URL})
    kb.adjust(1)
    return kb.as_markup()

@dp.message(F.text == "/start")
async def start(m: Message):
    if await is_subscribed(m.from_user.id):
        await m.answer("Доступ открыт ✅", reply_markup=kb_app())
    else:
        await m.answer(
            "Доступ к приложению есть только у подписчиков канала @petrov_brand.\n\n"
            "1) Подпишись на канал\n"
            "2) Нажми «Проверить подписку»",
            reply_markup=kb_sub()
        )

@dp.callback_query(F.data == "check")
async def check(c: CallbackQuery):
    if await is_subscribed(c.from_user.id):
        await c.message.edit_text("Доступ открыт ✅", reply_markup=kb_app())
    else:
        await c.answer("Подписка не найдена. Подпишись и попробуй ещё раз.", show_alert=True)

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
