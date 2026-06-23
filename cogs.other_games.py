import discord
from discord.ext import commands
import random

class OtherGamesCog(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="بومب")
    async def bomb(self, ctx):
        await ctx.send("💣 لعبة البومب!\nالقنبلة بتنفجر... مررها بسرعة!")

    @commands.command(name="كراسي", aliases=["chairs"])
    async def musical_chairs(self, ctx):
        await ctx.send("🎵 لعبة الكراسي جاهزة!\nاكتب ready عشان نبدأ")

    @commands.command(name="مافيا")
    async def mafia(self, ctx):
        await ctx.send("🕵️ لعبة المافيا!\nاكتب !انضم للانضمام (تحتاج 5+ لاعبين)")

    @commands.command(name="اكس_او", aliases=["xox", "ttt"])
    async def tictactoe(self, ctx, member: discord.Member = None):
        if not member:
            await ctx.send("استخدم: `!اكس_او @اللاعب`")
            return
        await ctx.send(f"**{ctx.author.mention} vs {member.mention}**\nاكتب رقم الخانة (1-9)")

async def setup(bot):
    await bot.add_cog(OtherGamesCog(bot))