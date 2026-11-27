import discord
from discord.ext import commands
from engine import Context
import games as games
from helpers.Tools import *
from games import button_games as btn
import random
import asyncio


class _games(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    """Games commands"""

    def help_custom(self):
        emoji = '<:games:1434186268320858122>'
        label = "Games Commands"
        description = ""
        return emoji, label, description

    @commands.group()
    async def __Games__(self, ctx: commands.Context):
        """`blackjack` , `chess` , `tic-tac-toe` , `country-guesser` , `rps` , `lights-out` , `wordle` , `2048` , `memory-game` , `number-slider` , `battleship` , `connect-four` , `slots`"""


    @commands.hybrid_command(name="chess",
    help="Play Chess with a user.",
    usage="Chess <user>",
    hidden=True)
    @blacklist_check()
    @ignore_check()
    @commands.cooldown(1, 3, commands.BucketType.user)
    @commands.max_concurrency(5, per=commands.BucketType.default, wait=False)
    @commands.guild_only()
    async def _chess(self, ctx: Context, player: discord.Member):
        if player == ctx.author:
            await ctx.send("You Cannot play game with yourself!",
            mention_author=False)
        elif player.bot:
            await ctx.send("You cannot play with bots!")
        else:
            game = btn.BetaChess(white=ctx.author, black=player)
            await game.start(ctx)


    @commands.hybrid_command(name="rps",
    help="Play Rock Paper Scissor with bot/user.",
    aliases=["rockpaperscissors"],
    usage="Rockpaperscissors",
    hidden=True)
    @blacklist_check()
    @ignore_check()
    @commands.cooldown(1, 3, commands.BucketType.user)
    @commands.max_concurrency(5, per=commands.BucketType.default, wait=False)
    @commands.guild_only()
    async def _rps(self, ctx: Context, player: discord.Member = None):
        game = btn.BetaRockPaperScissors(player)
        await game.start(ctx, timeout=120)

    @commands.hybrid_command(name="tic-tac-toe",
    help="play tic-tac-toe game with a user.",
    aliases=["ttt", "tictactoe"],
    usage="Ticktactoe <member>",
    hidden=True)
    @blacklist_check()
    @ignore_check()
    @commands.cooldown(1, 3, commands.BucketType.user)
    @commands.max_concurrency(5, per=commands.BucketType.user, wait=False)
    @commands.guild_only()
    async def _ttt(self, ctx: Context, player: discord.Member):
        if player == ctx.author:
            await ctx.send("You Cannot play game with yourself!",
            mention_author=False)
        elif player.bot:
            await ctx.send("You cannot play with bots!")
        else:
            game = btn.BetaTictactoe(cross=ctx.author, circle=player)
            await game.start(ctx, timeout=30)

    @commands.hybrid_command(name="wordle",
    help="Wordle Game | Play with bot.",
    usage="Wordle",
    hidden=True)
    @blacklist_check()
    @ignore_check()
    @commands.cooldown(1, 3, commands.BucketType.user)
    @commands.max_concurrency(3, per=commands.BucketType.default, wait=False)
    @commands.guild_only()
    async def _wordle(self, ctx: Context):
        game = games.Wordle()
        await game.start(ctx, timeout=120)

    @commands.hybrid_command(name="2048",
    help="Play 2048 game with bot.",
    aliases=["twenty48"],
    usage="2048",
    hidden=True)
    @blacklist_check()
    @ignore_check()
    @commands.cooldown(1, 3, commands.BucketType.user)
    @commands.max_concurrency(3, per=commands.BucketType.default, wait=False)
    @commands.guild_only()
    async def _2048(self, ctx: Context):
        game = btn.BetaTwenty48()
        await game.start(ctx, win_at=2048)

    @commands.hybrid_command(name="memory-game",
    help="How strong is your memory?",
    aliases=["memory"],
    usage="memory-game",
    hidden=True)
    @blacklist_check()
    @ignore_check()
    @commands.cooldown(1, 3, commands.BucketType.user)
    @commands.max_concurrency(3, per=commands.BucketType.default, wait=False)
    @commands.guild_only()
    async def _memory(self, ctx: Context):
        game = btn.MemoryGame()
        await game.start(ctx)

    @commands.hybrid_command(name="number-slider",
    help="slide numbers with bot",
    aliases=["slider"],
    usage="slider",
    hidden=True)
    @blacklist_check()
    @ignore_check()
    @commands.cooldown(1, 3, commands.BucketType.user)
    @commands.max_concurrency(3, per=commands.BucketType.default, wait=False)
    @commands.guild_only()
    async def _number_slider(self, ctx: Context):
        game = btn.NumberSlider()
        await game.start(ctx)

    @commands.hybrid_command(name="battleship",
    help="Play battleship game with your friend.",
    aliases=["battle-ship"],
    usage="battleship <user>",
    hidden=True)
    @blacklist_check()
    @ignore_check()
    @commands.cooldown(1, 3, commands.BucketType.user)
    @commands.max_concurrency(3, per=commands.BucketType.default, wait=False)
    @commands.guild_only()
    async def _battle(self, ctx: Context, player: discord.Member):
        game = btn.BetaBattleShip(player1=ctx.author, player2=player)
        await game.start(ctx)

    @commands.group(name="country-guesser",
    help="Guess name of the country by flag.",
    aliases=["guess", "guesser", "countryguesser"],
    usage="country-guesser",
    hidden=True)
    @commands.guild_only()
    async def _country_guesser(self, ctx: Context):
        if ctx.invoked_subcommand is None:
            await ctx.send_help("country-guesser")

    @_country_guesser.command(name="start",
    help="Starts the country guesser game. It's a 100 Seconds Game so suggested to play in a SPECIFIC CHANNEL.")
    async def _start_country_guesser(self, ctx: Context):
        game = games.CountryGuesser(is_flags=True, hints=2)
        await game.start(ctx)

    @commands.hybrid_command(name="connectfour",
    help="Play Connect Four game with user.",
    aliases=["c4", "connect-four", "connect4"],
    usage="connectfour <user>",
    hidden=True)
    @blacklist_check()
    @ignore_check()
    @commands.cooldown(1, 3, commands.BucketType.user)
    @commands.max_concurrency(1, per=commands.BucketType.user, wait=False)
    @commands.guild_only()
    async def _connectfour(self, ctx: Context, player: discord.Member):
        if player == ctx.author:
            await ctx.send("You cannot play against yourself!")
        elif player.bot:
            await ctx.send("You cannot play with bots!")
        else:
            game = games.ConnectFour(red=ctx.author, blue=player)
            await game.start(ctx, timeout=300)



    @commands.hybrid_command(name="lights-out",
    help="Play Lights Show game with bot.",
    aliases=["lightsout"],
    usage="Lights-out",
    hidden=True)
    @blacklist_check()
    @ignore_check()
    @commands.cooldown(1, 3, commands.BucketType.user)
    @commands.max_concurrency(3, per=commands.BucketType.default, wait=False)
    @commands.guild_only()
    async def _lights_show(self, ctx: Context):
        game = btn.LightsOut()
        await game.start(ctx)

"""
: ! zvtxr4tnx._ !
    + Discord: zvtxr4tnx._
    + Community: https://dsc.gg/zvtxr4tnx._ (Truxx)
    + for any queries reach out Community or DM me.
"""
