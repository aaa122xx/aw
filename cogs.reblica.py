import discord
from discord.ext import commands
import random

class ReplicaCog(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="ريبليكا", aliases=["replica"])
    async def replica(self, ctx):
        options = ["جماد", "حيوان", "إنسان"]
        things = {
            "جماد": ["كرسي", "سيارة", "هاتف", "لابتوب", "طاولة"],
            "حيوان": ["قطة", "كلب", "أسد", "طائر", "سمكة", "حصان"],
            "إنسان": ["مبرمج", "لاعب", "مغني", "طبيب", "شرطي", "معلم"]
        }
        cat = random.choice(options)
        await ctx.send(f"**🎭 ريبليكا**\n**الفئة:** {cat}\n**الشيء:** {random.choice(things[cat])}")

async def setup(bot):
    await bot.add_cog(ReplicaCog(bot))