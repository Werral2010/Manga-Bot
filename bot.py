from aiogram import Bot, Dispatcher, executor, types

API_TOKEN = "8734429945:AAHE23sNdipfp5zn7jrlSdrHEuQc0-mEaNk"

bot = Bot(token=API_TOKEN)
dp = Dispatcher(bot)

menu = types.ReplyKeyboardMarkup(resize_keyboard=True)
menu.add("📚 Mangalar")
menu.add("⭐ VIP Kanal")
menu.add("📩 Murojat")

@dp.message_handler(commands=['start'])
async def start(message: types.Message):
    await message.answer("Assalomu alaykum Manga botga xush kelibsiz", reply_markup=menu)

@dp.message_handler(lambda message: message.text == "📚 Mangalar")
async def manga(message: types.Message):
    text = """
📚 Mangalar ro'yxati

1. Fkq
2. Temir qon
3. Sir kuch tartibsizlik
4. Dragon tamer
5. Goblindan Goblin god gacha
6. Daydi oy jangchisi
7. Cheksiz gacha
"""
    await message.answer(text)

@dp.message_handler(lambda message: message.text == "⭐ VIP Kanal")
async def vip(message: types.Message):
    await message.answer("VIP kanal: https://t.me/Werral_Pro")

@dp.message_handler(lambda message: message.text == "📩 Murojat")
async def murojat(message: types.Message):
    await message.answer("Murojat uchun: https://t.me/Werral_Pro")

if __name__ == '__main__':
    executor.start_polling(dp, skip_updates=True)
