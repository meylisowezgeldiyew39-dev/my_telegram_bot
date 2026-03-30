import asyncio
import logging
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

# Botuňyzyň tokenini şu ýere ýazyň
API_TOKEN = '8691915170:AAGvXWUzTo3TGxDSuoP1RJ9ZJDKncn5orlU'

# Loglary sazlamak
logging.basicConfig(level=logging.INFO)

# Boty we Dispatcher-i başlatmak
bot = Bot(token=API_TOKEN)
dp = Dispatcher()

# Esasy menýu (Düwmeler)
main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🛢 Ýaglar"), KeyboardButton(text="🔊 Kolonkalar")],
        [KeyboardButton(text="📺 Telewizorlar")]
    ],
    resize_keyboard=True
)

# Harytlar barada maglumat (Mysal üçin)
products = {
    "🛢 Ýaglar": {
        "name": "Motor ýagy - Totachi 5W-30",
        "price": "500 TMT",
        "image": "https://images.unsplash.com/photo-1635843104334-927622c19e34?q=80&w=500",
        "desc": "Ýokary hilli motor ýagy."
    },
    "🔊 Kolonkalar": {
        "name": "JBL PartyBox 310",
        "price": "4500 TMT",
        "image": "https://images.unsplash.com/photo-1545454675-3531b543be5d?q=80&w=500",
        "desc": "Güýçli sesli we yşykly kolonka."
    },
    "📺 Telewizorlar": {
        "name": "Samsung Crystal UHD 55",
        "price": "8000 TMT",
        "image": "https://images.unsplash.com/photo-1593359677879-a4bb92f829d1?q=80&w=500",
        "desc": "4K durulykda täze nesil telewizor."
    }
}


@dp.message(Command("start"))
async def send_welcome(message: types.Message):
    await message.answer("Salam! Onlaýn dükana hoş geldiňiz. Saýlaň:", reply_markup=main_menu)


@dp.message(F.text.in_(["🛢 Ýaglar", "🔊 Kolonkalar", "📺 Telewizorlar"]))
async def show_product(message: types.Message):
    item = products[message.text]

    caption = f"📦 **{item['name']}**\n\n📝 Maglumat: {item['desc']}\n💰 Bahasy: {item['price']}"

    try:
        # Surat ugratmak
        await message.answer_photo(photo=item['image'], caption=caption, parse_mode="Markdown")
    except Exception as e:
        # Suratda ýalňyşlyk bolsa diňe tekstini ugratmak
        await message.answer(caption + f"\n\n(Suraty ýüklemekde säwlik boldy)")


async def main():
    await dp.start_polling(bot)


if __name__ == '__main__':
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Bot saklandy")