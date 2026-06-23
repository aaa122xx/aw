import discord
from discord.ext import commands
import random
from PIL import Image, ImageDraw
import io

class RouletteCog(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="روليت", aliases=["roulette"])
    async def roulette(self, ctx, bet: int = None, color: str = None):
        if bet is None or color is None:
            await ctx.send("**استخدام:** !روليت <المبلغ> <لون>`\nالألوان: `غامق | متوسط | `فاتح`")
            return

        user = self.bot.get_cog("ShopCog").get_balance(ctx.author.id)
        if bet > user["points"] or bet <= 0:
            await ctx.send("❌ مبلغ غير صالح!")
            return

        # رسم الروليت
        img = Image.new('RGB', (500, 500), color='#0a1f3d')
        draw = ImageDraw.Draw(img)
        colors = ["#001f3f", "#0074D9", "#7FDBFF"]
        for i, c in enumerate(colors):
            draw.pieslice([50,50,450,450], start=i*120, end=(i+1)*120, fill=c)
        
        draw.text((190, 210), "🎰", fill="white")
        draw.text((170, 80), "سيرفرك", fill="gold")

        img_byte = io.BytesIO()
        img.save(img_byte, format='PNG')
        img_byte.seek(0)

        choices = ["غامق", "متوسط", "فاتح"]
        result = random.choice(choices)
        win = bet * 3 if result in color else 0

        file = discord.File(img_byte, filename="roulette.png")
        await ctx.send(file=file, content=f"**النتيجة: {result}**")

        if win > 0:
            user["points"] += win
            await ctx.send(f"🎉 فزت! +{win} نقطة")
        else:
            user["points"] -= bet
            await ctx.send("😔 خسرت...")

        self.bot.get_cog("ShopCog").save_economy()

async def setup(bot):
    await bot.add_cog(RouletteCog(bot))