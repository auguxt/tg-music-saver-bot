<h1 align="center">🎵 tg-music-saver-bot</h1>

<p align="center">
  A dead-simple Telegram bot that downloads any song as a 320kbps MP3<br>
  and saves it directly to your private Telegram group or channel.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/python-3.10+-blue?style=flat-square" />
  <img src="https://img.shields.io/badge/telegram--bot-21.6-blue?style=flat-square" />
  <img src="https://img.shields.io/badge/quality-320kbps-brightgreen?style=flat-square" />
  <img src="https://img.shields.io/badge/license-MIT-orange?style=flat-square" />
</p>

---

## What it does

Send the bot a **song name** or a **YouTube URL** — it downloads the audio as a high quality MP3 and sends it straight to your Telegram group or channel. That's it.

```
You → Bot:   Jai Ho AR Rahman
Bot → You:   ⏳ Downloading...
Bot → You:   ✅ Jai Ho — saved to your group!
Group:        🎵 [MP3 file ready to download offline]
```

---

## Features

- 🎵 Song name → auto finds and downloads
- 🔗 YouTube URL → direct download
- 📻 320kbps MP3 quality
- 💾 Sends straight to your Telegram group/channel
- 🪶 Minimal — under 60 lines of code

---

## Requirements

- Python 3.10+
- ffmpeg installed on your system
- A Telegram Bot Token
- A Telegram Group or Channel ID

---

## Setup

### 1. Clone the repo

```bash
git clone https://github.com/YOUR_USERNAME/tg-music-saver-bot.git
cd tg-music-saver-bot
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Install ffmpeg

**Ubuntu / Debian**
```bash
sudo apt install ffmpeg
```

**macOS**
```bash
brew install ffmpeg
```

**Windows**
Download from https://ffmpeg.org/download.html and add to PATH.

### 4. Create your Telegram Bot

1. Open Telegram → search **@BotFather**
2. Send `/newbot` and follow the steps
3. Copy the **Bot Token**

### 5. Get your Group / Channel ID

1. Add **@JsonDumpBot** to your group or channel
2. Send any message there
3. Copy the `id` field from the JSON output
4. It will look like `-5157468529` or `-1001234567890`
5. Add your bot as **Admin** in the group/channel

### 6. Set environment variables

```bash
cp .env.example .env
```

Edit `.env`:
```
BOT_TOKEN=1234567890:ABCDefghIJKlmnOP
CHANNEL_ID=-5157468529
```

Then load and run:

```bash
# Linux / macOS
export $(cat .env | xargs)
python bot.py

# Windows
set BOT_TOKEN=your_token
set CHANNEL_ID=your_channel_id
python bot.py
```

---

## Usage

| You send | Bot does |
|---|---|
| `Shape of You Ed Sheeran` | Searches YouTube, downloads top result |
| `https://youtube.com/watch?v=abc` | Downloads that exact video |
| `/start` | Shows help message |

---

## Run 24/7 for free

### Railway (recommended)

1. Push this repo to GitHub
2. Go to [railway.app](https://railway.app) → New Project → Deploy from GitHub
3. Add environment variables: `BOT_TOKEN` and `CHANNEL_ID`
4. Deploy — runs 24/7 for free

### Keep alive on your PC (Linux)

```bash
nohup python bot.py &
```

---

## Troubleshooting

| Error | Fix |
|---|---|
| `Chat not found` | Bot is not added to the group, or wrong CHANNEL_ID format |
| `Button_data_invalid` | Using an old version — pull latest |
| `ffmpeg not found` | Install ffmpeg and add to PATH |
| `BOT_TOKEN not set` | Set environment variables before running |

---

## License

MIT — free to use, modify, and share.

---

<p align="center">Made with ❤️ · Works great for personal music libraries on Telegram</p>
