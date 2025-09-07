import logging
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
import asyncio

# Yaha apna Bot Token daalna
TOKEN = "7517069272:AAFpcwqAY7KRwA8rtLe0SYS7WmN8sGQYAa8"

# Logging enable karo
logging.basicConfig(level=logging.INFO)

# Bot setup
bot = Bot(token=TOKEN)
dp = Dispatcher()

# Start command handle karo
@dp.message(Command("start"))
async def start_command(message: types.Message):
    await message.reply(
        "👋 ʜᴇʟʟᴏ!\n\n"
        "👉 ᴍᴜᴊʜᴇ ᴋᴏɪ ʙʜɪ ꜰɪʟᴇ ʙʜᴇᴊᴏ — ᴠɪᴅᴇᴏ, ᴘʜᴏᴛᴏ, ᴍᴜꜱɪᴄ, ᴅᴏᴄᴜᴍᴇɴᴛ, ᴀᴘᴋ, ꜱᴛɪᴄᴋᴇʀ, ᴋᴜᴄʜ ʙʜɪ.\n"
        "​ᴍᴀɪɴ ᴛᴜʀᴀɴᴛ ᴜꜱᴋᴀ ꜰɪʟᴇ_ɪᴅ ʙᴀᴛᴀ ᴅᴜɴɢᴀ ✅"
    )

# Har file ka file_id nikalne ka function
@dp.message()
async def get_file_id(message: types.Message):
    file_id = None
    file_type = None

    if message.document:  # APK, PDF, ZIP, DOCX, etc.
        file_id = message.document.file_id
        file_type = f"📂 Document: {message.document.file_name}"
    elif message.video:
        file_id = message.video.file_id
        file_type = "🎥 Video"
    elif message.audio:
        file_id = message.audio.file_id
        file_type = "🎵 Audio"
    elif message.voice:
        file_id = message.voice.file_id
        file_type = "🎙 Voice"
    elif message.photo:
        file_id = message.photo[-1].file_id
        file_type = "🖼 Photo"
    elif message.sticker:
        file_id = message.sticker.file_id
        file_type = "🌟 Sticker"
    elif message.animation:
        file_id = message.animation.file_id
        file_type = "🎞 GIF"
# ✅ APK File Check — Correct Way
    elif message.document:
        if message.document.mime_type == "application/vnd.android.package-archive":
            file_id = message.document.file_id
            file_type = "apk"  

    if file_id:
        await message.reply(
            f"{file_type} ka File ID:\n\n`{file_id}`", parse_mode="Markdown"
        )
         # Agar kuch bhi nahi mila
    if file_id:
        # 📋 Copy Button
        keyboard = [[InlineKeyboardButton("📋 COPY CODE", switch_inline_query=file_id)]]
        reply_markup = InlineKeyboardMarkup(keyboard)

        update.message.reply_text(
            f"✅ {file_type} ka File ID:\n\n`{file_id}`",
            reply_markup=reply_markup,
            parse_mode=ParseMode.MARKDOWN
        )
    else:
        await message.reply("❌ ʏᴇʜ ꜰɪʟᴇ ꜱᴜᴘᴘᴏʀᴛᴇᴅ ɴᴀʜɪ ʜᴀɪ!")

# Bot start karna
async def main():
    print("🤖 File ID Bot Started...")
    await dp.start_polling(bot)

if __name__== "__main__":
    asyncio.run(main())