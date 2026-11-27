import discord
import time
from discord.ext import commands
from discord.ui import Button, View, button
from discord import ButtonStyle
from helpers.Tools import getConfig, get_ignore_data
import aiosqlite


class MentionView(View):
    def __init__(self, ctx, bot, prefix):
        super().__init__(timeout=60)
        self.ctx = ctx
        self.bot = bot
        self.prefix = prefix
        self.message = None
        
        sys_button = Button(label="System", style=ButtonStyle.gray, custom_id="sys", disabled=False)
        sys_button.callback = self.system_callback
        self.add_item(sys_button)
        
        links_button = Button(label="Links", style=ButtonStyle.gray, custom_id="linkss", disabled=False)
        links_button.callback = self.links_callback
        self.add_item(links_button)
        
        home_button = Button(emoji="<:home:1434186263380099102>", style=ButtonStyle.gray, custom_id="homm", disabled=True)
        home_button.callback = self.home_callback
        self.add_item(home_button)
    
    async def interaction_check(self, interaction):
        if interaction.user != self.ctx.author:
            await interaction.response.send_message(
                "That's not your session run: Tag Me to create your own.",
                ephemeral=True
            )
            return False
        return True
    
    def update_buttons(self, active):
        for item in self.children:
            if hasattr(item, 'custom_id'):
                item.disabled = (item.custom_id == active)
    
    async def system_callback(self, interaction):
        self.update_buttons("sys")
        embed = self.get_system_embed()
        await interaction.response.edit_message(embed=embed, view=self)
    
    async def links_callback(self, interaction):
        self.update_buttons("linkss")
        embed = self.get_links_embed()
        await interaction.response.edit_message(embed=embed, view=self)
    
    async def home_callback(self, interaction):
        self.update_buttons("homm")
        embed = self.get_home_embed()
        await interaction.response.edit_message(embed=embed, view=self)
    
    def get_home_embed(self):
        custom_image_url = "https://cdn.discordapp.com/attachments/1386644896622055435/1387413915759022160/Fun_Purple_Girl_Gamer_Illustration_Twitch_Banner_20250618_132215_0000.png"
        
        embed = discord.Embed(
            color=0xFF0000,
            description=(
                f"> **Hey {self.ctx.author.mention}**,\n"
                f"> **Prefix For This Server `{self.prefix}`**\n\n"
                f"- ___Type {self.prefix}help for more information.___"
            )
        )
        embed.set_thumbnail(url=self.ctx.author.display_avatar.url)
        embed.set_image(url=custom_image_url)
        embed.set_footer(
            text="Love From Truxx's Team <3",
            icon_url=self.bot.user.display_avatar.url
        )
        return embed
    
    def get_system_embed(self):
        guild_count = len(self.bot.guilds)
        channel_count = len(set(self.bot.get_all_channels()))
        user_count = sum(len(g.members) for g in self.bot.guilds)
        commands_count = len(set(self.bot.walk_commands()))
        
        embed = discord.Embed(color=0xFF0000)
        embed.set_footer(
            text="Powered by zvtxr4tnx._",
            icon_url=self.ctx.author.display_avatar.url
        )
        embed.description = (
            f"**System Information**\n"
            f"> . Bot Name : {self.bot.user.name}\n"
            f"> . Servers : {guild_count}\n"
            f"> . Channels : {channel_count}\n"
            f"> . Users : {user_count}\n"
            f"> . Discord.py : v{discord.__version__}\n"
            f"> . Total Commands : {commands_count}\n"
            f"> . Ping : {round(self.bot.latency * 1000)}ms"
        )
        return embed
    
    def get_links_embed(self):
        embed = discord.Embed(color=0xFF0000, title="**__Links__**")
        embed.description = (
            ">>> ***Invite Links: [Click Me](https://dsc.gg/zvtxr4tnx._)\n"
            "Support Server Link [Click Me](https://dsc.gg/zvtxr4tnx._)\n"
            "Privacy Policy Link: [Click Me](https://dsc.gg/zvtxr4tnx._)\n"
            "Vote Link: [Click Me](https://dsc.gg/zvtxr4tnx._)***"
        )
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


class Mention(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.color = 0xFF0000
        self.bot_name = "Truxx"

    async def is_blacklisted(self, message):
        async with aiosqlite.connect("db/block.db") as db:
            cursor = await db.execute("SELECT 1 FROM guild_blacklist WHERE guild_id = ?", (message.guild.id,))
            if await cursor.fetchone():
                return True

            cursor = await db.execute("SELECT 1 FROM user_blacklist WHERE user_id = ?", (message.author.id,))
            if await cursor.fetchone():
                return True

        return False

    @commands.Cog.listener()
    async def on_message(self, message):
        if message.author.bot or not message.guild:
            return

        if await self.is_blacklisted(message):
            return

        ignore_data = await get_ignore_data(message.guild.id)
        if str(message.author.id) in ignore_data["user"] or str(message.channel.id) in ignore_data["channel"]:
            return

        if message.reference and message.reference.resolved:
            if isinstance(message.reference.resolved, discord.Message):
                if message.reference.resolved.author.id == self.bot.user.id:
                    return

        guild_id = message.guild.id
        data = await getConfig(guild_id)
        prefix = data["prefix"]

        if self.bot.user in message.mentions:
            if len(message.content.strip().split()) == 1:
                view = MentionView(message, self.bot, prefix)
                embed = view.get_home_embed()
                
                msg = await message.channel.send(embed=embed, view=view)
                view.message = msg


"""
: ! zvtxr4tnx._ !
    + Discord: zvtxr4tnx._
    + Community: https://dsc.gg/zvtxr4tnx._ (Truxx)
    + for any queries reach out Community or DM me.
"""
