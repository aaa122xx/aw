import discord
from discord.ext import commands
import json
import os

DATA_FILE = "../data/economy.json"

class ShopCog(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        os.makedirs("../data", exist_ok=True)
        self.load_economy()

    def load_economy(self):
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                self.economy = json.load(f)
        else:
            self.economy = {}

    def save_economy(self):
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(self.economy, f, ensure_ascii=False, indent=4)

    def get_balance(self, user_id):
        return self.economy.setdefault(str(user_id), {"points": 1000, "inventory": {}})

    @commands.command(name="متجر")
    async def shop(self, ctx):
        embed = discord.Embed(title="🛒 متجر الروليت", color=0x0000FF)
        embed.add_field(name="🛡️ حماية", value="500 نقطة", inline=False)
        embed.add_field(name="💀 تهكير", value="800 نقطة", inline=False)
        embed.add_field(name="🎯 قنص", value="1200 نقطة", inline=False)
        await ctx.send(embed=embed)

    @commands.command(name="شراء")
    async def buy(self, ctx, *, item=None):
        if not item:
            return await ctx.send("!شراء <السلعة>")
        prices = {"حماية":500, "تهكير":800, "قنص":1200}
        user = self.get_balance(ctx.author.id)
        item = item.strip()
        if item in prices and user["points"] >= prices[item]:
            user["points"] -= prices[item]
            user["inventory"][item] = user["inventory"].get(item, 0) + 1
            self.save_economy()
            await ctx.send(f"✅ تم شراء {item}!")
        else:
            await ctx.send("نقاطك غير كافية أو السلعة غير موجودة!")

async def setup(bot):
    await bot.add_cog(ShopCog(bot))