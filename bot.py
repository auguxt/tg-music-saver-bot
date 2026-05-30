import os, asyncio, re, yt_dlp
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

BOT_TOKEN  = os.environ.get("BOT_TOKEN")
CHANNEL_ID = os.environ.get("CHANNEL_ID")
DIR        = "downloads"
os.makedirs(DIR, exist_ok=True)

YT_RX = re.compile(r"(?:youtube\.com/watch\?v=|youtu\.be/)([\w-]{11})")

def get_mp3(query):
    is_url = bool(YT_RX.search(query))
    opts = {
        "format": "bestaudio/best",
        "outtmpl": f"{DIR}/%(title)s.%(ext)s",
        "postprocessors": [{"key": "FFmpegExtractAudio",
                            "preferredcodec": "mp3", "preferredquality": "320"}],
        "quiet": True,
        "noplaylist": True,
    }
    try:
        with yt_dlp.YoutubeDL(opts) as ydl:
            info = ydl.extract_info(query if is_url else f"ytsearch1:{query}", download=True)
            if not is_url:
                info = info["entries"][0]
        for f in os.listdir(DIR):
            if f.endswith(".mp3"):
                return os.path.join(DIR, f), info.get("title", "song")
    except Exception as e:
        print(f"[error] {e}")
    return None, None

async def start(u: Update, _):
    await u.message.reply_text(
        "🎵 *Music Saver Bot*\n\n"
        "Send me a song name or YouTube URL\n"
        "and I'll download the MP3 to your group.\n\n"
        "Example:\n"
        "`Blinding Lights Weeknd`\n"
        "`https://youtube.com/watch?v=...`",
        parse_mode="Markdown"
    )

async def handle(u: Update, ctx: ContextTypes.DEFAULT_TYPE):
    text = u.message.text.strip()
    msg  = await u.message.reply_text("⏳ Downloading...")

    path, title = await asyncio.get_event_loop().run_in_executor(None, get_mp3, text)

    if not path:
        return await msg.edit_text("❌ Not found. Try a different name or URL.")

    await msg.edit_text("📤 Sending to group...")
    try:
        with open(path, "rb") as f:
            await ctx.bot.send_audio(chat_id=CHANNEL_ID, audio=f, title=title)
        await msg.edit_text(f"✅ *{title}*\nSaved to your group!", parse_mode="Markdown")
    except Exception as e:
        await msg.edit_text(f"❌ {e}")
    finally:
        try: os.remove(path)
        except: pass

if not BOT_TOKEN or not CHANNEL_ID:
    raise RuntimeError("Set BOT_TOKEN and CHANNEL_ID environment variables first.")

app = ApplicationBuilder().token(BOT_TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle))
print("🎵 Music Saver Bot running...")
app.run_polling()
