import discord
import time
import aiosqlite
from discord import Embed, ButtonStyle
from discord.ui import Button, View
from discord.ext import commands
from helpers.Tools import blacklist_check, ignore_check


class StatsView(View):
    def __init__(self, ctx, bot, guild_count, user_count, channel_count, commands_count, start_timestamp):
        super().__init__(timeout=60)
        self.ctx = ctx
        self.bot = bot
        self.guild_count = guild_count
        self.user_count = user_count
        self.channel_count = channel_count
        self.commands_count = commands_count
        self.start_timestamp = start_timestamp
        self.message = None
        
        self.statics_button = Button(label="Statics", style=ButtonStyle.gray, disabled=True, custom_id="st")
        self.statics_button.callback = self.statics_callback
        self.add_item(self.statics_button)
        
        self.links_button = Button(label="Links", style=ButtonStyle.gray, custom_id="imp")
        self.links_button.callback = self.links_callback
        self.add_item(self.links_button)
        
        self.servers_button = Button(label=f"{guild_count} Servers", style=ButtonStyle.red, disabled=True)
        self.add_item(self.servers_button)
        
        self.users_button = Button(label=f"{user_count} Users", style=ButtonStyle.red, disabled=True)
        self.add_item(self.users_button)
        
        self.ping_button = Button(label=f"{round(bot.latency * 1000)}ms", style=ButtonStyle.red, disabled=True)
        self.add_item(self.ping_button)
    
    async def interaction_check(self, interaction):
        if interaction.user != self.ctx.author:
            await interaction.response.send_message(
                f"That's not your session run: `{self.ctx.prefix}botinfo` to create your own.",
                ephemeral=True
            )
            return False
        return True
    
    def update_buttons(self, active):
        self.statics_button.disabled = (active == "st")
        self.links_button.disabled = (active == "imp")
    
    async def statics_callback(self, interaction):
        self.update_buttons("st")
        embed = self.get_statics_embed()
        await interaction.response.edit_message(embed=embed, view=self)
    
    async def links_callback(self, interaction):
        self.update_buttons("imp")
        embed = self.get_links_embed()
        await interaction.response.edit_message(embed=embed, view=self)
    
    def get_statics_embed(self):
        embed = Embed(color=0xFF0000)
        embed.set_author(name=f"{self.bot.user.name} Information", icon_url=self.bot.user.display_avatar.url)
        embed.description = (
            f">>> . Bot Name : {self.bot.user.name}\n"
            f". Servers : {self.guild_count}\n"
            f". Channels : {self.channel_count}\n"
            f". Users : {self.user_count}\n"
            f". Discord.py : v{discord.__version__}\n"
            f". Total Commands : {self.commands_count}\n"
            f". Uptime : <t:{self.start_timestamp}:R>\n"
            f". Ping : {round(self.bot.latency * 1000)}ms"
        )
        embed.set_footer(text="Powered by zvtxr4tnx._", icon_url=self.ctx.author.display_avatar.url)
        return embed
    
    def get_links_embed(self):
        embed = Embed(color=0xFF0000)
        embed.description = (
            "> *[zvtxr4tnx._](https://dsc.gg/zvtxr4tnx._)\n"
            "> [Truxx Website](https://dsc.gg/zvtxr4tnx._)\n"
            "> [Support Server](https://dsc.gg/zvtxr4tnx._)*"
        )
        embed.set_footer(text="Powered by zvtxr4tnx._", icon_url=self.bot.user.display_avatar.url)
        return embed
    
    async def on_timeout(self):
        for item in self.children:
            if hasattr(item, 'disabled'):
                item.disabled = True
        try:
            if self.message:
                await self.message.edit(view=self)
        except:
            pass


class Stats(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.start_time = time.time()
        self.total_songs_played = 0
        self.bot.loop.create_task(self.setup_database())

    async def setup_database(self):
        async with aiosqlite.connect("db/stats.db") as db:
            await db.execute("CREATE TABLE IF NOT EXISTS stats (key TEXT PRIMARY KEY, value INTEGER)")
            await db.commit()
            
            async with db.execute("SELECT value FROM stats WHERE key = 'total_songs_played'") as cursor:
                row = await cursor.fetchone()
                self.total_songs_played = row[0] if row else 0

    async def update_total_songs_played(self):
        async with aiosqlite.connect("db/stats.db") as db:
            await db.execute("INSERT OR REPLACE INTO stats (key, value) VALUES ('total_songs_played', ?)", (self.total_songs_played,))
            await db.commit()

    @commands.Cog.listener()
    async def on_wavelink_track_start(self, payload):
        self.total_songs_played += 1
        await self.update_total_songs_played()

    @commands.hybrid_command(name="stats", aliases=["botinfo", "botstats", "bi", "statistics"], help="Shows the bot's information.")
    @blacklist_check()
    @ignore_check()
    @commands.cooldown(1, 7, commands.BucketType.user)
    async def stats(self, ctx):
        guild_count = len(self.bot.guilds)
        user_count = sum(len(g.members) for g in self.bot.guilds)
        channel_count = len(set(self.bot.get_all_channels()))
        commands_count = len(set(self.bot.walk_commands()))
        start_timestamp = int(self.start_time)
        
        view = StatsView(ctx, self.bot, guild_count, user_count, channel_count, commands_count, start_timestamp)
        embed = view.get_statics_embed()
        
        message = await ctx.reply(embed=embed, view=view)
        view.message = message


"""
@Author: zvtxr4tnx._
    + Discord: Solcodez
    + Community: https://discord.strelix.xyz (zvtxr4tnx._)
    + for any queries reach out Community or DM me.
"""
"""
: ! zvtxr4tnx._ !
    + Discord: zvtxr4tnx._
    + Community: https://dsc.gg/zvtxr4tnx._ (Truxx)
    + for any queries reach out Community or DM me.
"""
