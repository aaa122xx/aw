import discord
from discord.ext import commands
import random

class MinesweeperCog(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="لغم", aliases=["mines"])
    async def minesweeper(self, ctx, size: int = 6):
        if size < 3 or size > 10:
            size = 6
        board = [["⬜"] * size for _ in range(size)]
        mines_count = size
        mines = random.sample(range(size*size), mines_count)
        for m in mines:
            r, c = divmod(m, size)
            board[r][c] = "💣"
        output = "\n".join("".join(row) for row in board)
        await ctx.send(f"**💣 لعبة اللغم ({size}x{size})**\n{output}\nاحذر اللغوم!")

async def setup(bot):
    await bot.add_cog(MinesweeperCog(bot))