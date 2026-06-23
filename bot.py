import discord
from discord.ext import commands
import os

# ====================== Keep Alive ======================
from flask import Flask
from threading import Thread

app = Flask('')

@app.route('/')
def home():
    return "Bot is alive 24/7 🔥"

def run():
    app.run(host='0.0.0.0', port=8080)

def keep_alive():
    t = Thread(target=run)
    t.start()
# =======================================================

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix='!', intents=intents)

async def load_cogs():
    for filename in os.listdir("./cogs"):
        if filename.endswith(".py"):
            try:
                await bot.load_extension(f"cogs.{filename[:-3]}")
                print(f"✅ تم تحميل: {filename}")
            except Exception as e:
                print(f"❌ خطأ في تحميل {filename}: {e}")

@bot.event
async def on_ready():
    print(f"✅ البوت شغال: {bot.user}")
    await bot.change_presence(activity=discord.Game(name="ألعاب السيرفر 🎮"))
    await load_cogs()

# =============== تشغيل البوت ===============
if __name__ == "__main__":
    keep_alive()

    TOKEN = os.getenv("TOKEN")
    if not TOKEN:
        print("❌ ضع التوكن في Environment Variables (اسمها TOKEN)")
    else:
        bot.run(TOKEN)