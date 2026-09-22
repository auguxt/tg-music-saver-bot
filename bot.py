import os, re, asyncio, shutil, tempfile
import yt_dlp
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

BOT_TOKEN  = os.environ.get("BOT_TOKEN")
CHANNEL_ID = os.environ.get("CHANNEL_ID")
# Comma-separated Telegram user IDs allowed to use the bot.
# Empty = ANYONE can use it (not recommended — your group fills up with strangers' songs).
ALLOWED = {int(x) for x in os.environ.get("ALLOWED_USER_IDS", "").replace(" ", "").split(",") if x}

DIR = "downloads"
os.makedirs(DIR, exist_ok=True)

YT_RX = re.compile(r"(?:youtube\.com/watch\?v=|youtu\.be/)([\w-]{11})")


def allowed(update: Update) -> bool:
    return not ALLOWED or update.effective_user.id in ALLOWED


def get_mp3(query, workdir):
    """Download `query` as MP3 into `workdir`; return (exact filepath, title)."""
    is_url = bool(YT_RX.search(query))
    opts = {
        "format": "bestaudio/best",
        "outtmpl": f"{workdir}/%(title)s.%(ext)s",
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
        # Use the exact file yt-dlp produced — never guess by listing the directory,
        # or a leftover file from an earlier request gets sent instead.
        return info["requested_downloads"][0]["filepath"], info.get("title", "song")
    except Exception as e:
        print(f"[error] {e}")
    return None, None


async def start(u: Update, _):
    if not allowed(u):
        return
    await u.message.reply_text(
        "🎵 Music Saver Bot\n\n"
        "Send me a song name or YouTube URL\n"
        "and I'll download the MP3 to your group.\n\n"
        "Example:\n"
        "Blinding Lights Weeknd\n"
        "https://youtube.com/watch?v=..."
    )


async def handle(u: Update, ctx: ContextTypes.DEFAULT_TYPE):
    if not allowed(u):
        return
    text = u.message.text.strip()
    msg = await u.message.reply_text("⏳ Downloading...")

    # One private directory per request: concurrent downloads can't collide
    workdir = tempfile.mkdtemp(prefix="dl_", dir=DIR)
    try:
        path, title = await asyncio.to_thread(get_mp3, text, workdir)

        if not path:
            return await msg.edit_text("❌ Not found. Try a different name or URL.")

        await msg.edit_text("📤 Sending to group...")
        try:
            with open(path, "rb") as f:
                await ctx.bot.send_audio(chat_id=CHANNEL_ID, audio=f, title=title)
            # No Markdown here: song titles often contain * _ ` and break parsing
            await msg.edit_text(f"✅ {title}\nSaved to your group!")
        except Exception as e:
            await msg.edit_text(f"❌ {e}")
    finally:
        shutil.rmtree(workdir, ignore_errors=True)


if __name__ == "__main__":
    if not BOT_TOKEN or not CHANNEL_ID:
        raise RuntimeError("Set BOT_TOKEN and CHANNEL_ID environment variables first.")
    if not ALLOWED:
        print("⚠️  ALLOWED_USER_IDS is not set — ANYONE who finds the bot can use it.")

    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle))
    print("🎵 Music Saver Bot running...")
    app.run_polling()
