from pyrogram import Client, filters
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton
import requests

API_ID = 1747265
API_HASH = "47f031293f55361c76c27da11916179b"
BOT_TOKEN = "8187225047:AAGBTxMhkLBiFFNhJHMUuDjGv0t1y5rUNkA"

app = Client("fftv_bot", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)


@app.on_message(filters.command("start") & filters.group)
async def start(client, message):
    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton("🍪 Cookie", callback_data="cookie")],
        [InlineKeyboardButton("🔄 Update", callback_data="update")]
    ])

    await message.reply_text("Select an action:", reply_markup=keyboard)


@app.on_callback_query()
async def callbacks(client, callback_query):

    if callback_query.data == "cookie":
        url = "https://beta.fftv.in/jtv.php"
    elif callback_query.data == "update":
        url = "https://beta.fftv.in/copy.php"
    else:
        return

    try:
        await callback_query.message.reply_text("⏳ Processing...")

        res = requests.get(url, timeout=30)
        text = res.text[:4000]

        await callback_query.message.reply_text(f"✅ Response:\n{text}")

    except Exception as e:
        await callback_query.message.reply_text(f"❌ Error:\n{e}")

    await callback_query.answer()


app.run()