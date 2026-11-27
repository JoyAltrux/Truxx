from discord .ext import commands 
from engine import Truxx ,Cog 
from helpers .Tools import getConfig 
import discord 
import logging 
from discord .ui import View ,Button 

logging .basicConfig (
level =logging .INFO ,
format ="\x1b[38;5;197m[\x1b[0m%(asctime)s\x1b[38;5;197m]\x1b[0m -> \x1b[38;5;197m%(message)s\x1b[0m",
datefmt ="%H:%M:%S",
)

client =Truxx ()

class Guild (Cog ):
    def __init__ (self ,client :Truxx ):
        self .client =client 

    @client .event 
    @commands .Cog .listener (name ="on_guild_join")
    async def on_guild_add (self ,guild :discord .Guild ):
        try :
            rope =[inv for inv in await guild .invites ()if inv .max_age ==0 and inv .max_uses ==0 ]
            ch =1324668336470102141 
            me =self .client .get_channel (ch )
            if me is None :
                logging .error (f"Channel with ID {ch} not found.")
                return 

            data =await getConfig (guild .id )
            prefix =data .get ("prefix","!")

            channels =len (set (self .client .get_all_channels ()))
            embed =discord .Embed (title =f"{guild.name}'s Information",color =0xFF0000 )
            embed .set_author (name ="Guild Joined")
            embed .set_footer (text =f"Added in {guild.name}")

            embed .add_field (
            name ="**__About__**",
            value =(
            f"**Name : ** {guild.name}\n**ID :** {guild.id}\n"
            f"**Owner <:owner_icon:1434792926457892955> :** {guild.owner} (<@{guild.owner_id}>)\n"
            f"<:enabled1:1434192238837239920> **Created At : **{guild.created_at.month}/{guild.created_at.day}/{guild.created_at.year}\n"
            f"<:members_icons:1434791669819117709> **Members :** {len(guild.members)}"
            ),
            inline =False 
            )
            embed .add_field (name ="**__Description__**",value =guild .description or "No description",inline =False )
            embed .add_field (
            name ="**__Members__**",
            value =(
            f"<:members_icons:1434791669819117709> Members : {len(guild.members)}\n"
            f"<:Peoples:1434808377157881920> Humans : {len([m for m in guild.members if not m.bot])}\n"
            f"<:Automod:1434186396805103738> Bots : {len([m for m in guild.members if m.bot])}"
            ),
            inline =False 
            )
            embed .add_field (
            name ="**__Channels__**",
            value =(
            f"<:ignore:1434783452527464459> Categories : {len(guild.categories)}\n"
            f"<:ignore:1434783452527464459> Text Channels : {len(guild.text_channels)}\n"
            f"<:icon_volume:1434791655487176807> Voice Channels : {len(guild.voice_channels)}\n"
            f"<:home:1434186263380099102> Threads : {len(guild.threads)}"
            ),
            inline =False 
            )
            embed .add_field (
            name ="__Bot Stats:__",
            value =f"Servers: `{len(self.client.guilds)}`\nUsers: `{len(self.client.users)}`\nChannels: `{channels}`",
            inline =False 
            )

            if guild .icon :
                embed .set_thumbnail (url =guild .icon .url )
            embed .timestamp =discord .utils .utcnow ()

            await me .send (f"{rope[0]}"if rope else "No Pre-Made Invite Found",embed =embed )

            if not guild .chunked :
                await guild .chunk ()

            welcome_embed =discord .Embed (
            description =(
            f"<:Redarrow1:1434787774623387740> Prefix For This Server is `{prefix}`\n"
            f"<:Redarrow1:1434787774623387740> Get Started with `{prefix}help`\n"
            f"<:Redarrow1:1434787774623387740> For guides, FAQ & help, join our **[Support Server](https://dsc.gg/zvtxr4tnx._)**"
            ),
            color =0xff0000 
            )
            welcome_embed .set_author (name ="Thanks for adding me!",icon_url =guild .me .display_avatar .url )
            welcome_embed .set_footer (
            text ="Powered by zvtxr4tnx._",
            icon_url ="https://i.ibb.co/TxtQNnyH/2400e46b-9674-4142-b2dc-73244e769c3b.png"
            )
            if guild .icon :
                welcome_embed .set_thumbnail (url =guild .icon .url )

            view =View ()
            view .add_item (Button (label ='Support',style =discord .ButtonStyle .link ,url ='https://dsc.gg/zvtxr4tnx._'))

            channel =discord .utils .get (guild .text_channels ,name ="general")
            if not channel :
                channels =[c for c in guild .text_channels if c .permissions_for (guild .me ).send_messages ]
                if channels :
                    channel =channels [0 ]
                else :
                    logging .error (f"No accessible text channel in {guild.name}")
                    return 

            await channel .send (embed =welcome_embed ,view =view )

        except Exception as e :
            logging .error (f"Error in on_guild_join: {e}")

    @client .event 
    @commands .Cog .listener (name ="on_guild_remove")
    async def on_guild_remove (self ,guild :discord .Guild ):
        try :
            ch =1324668336470102141 
            idk =self .client .get_channel (ch )
            if idk is None :
                logging .error (f"Channel with ID {ch} not found.")
                return 

            channels =len (set (self .client .get_all_channels ()))
            embed =discord .Embed (title =f"{guild.name}'s Information",color =0xFF0000 )
            embed .set_author (name ="Guild Removed")
            embed .set_footer (text =guild .name )

            embed .add_field (
            name ="**__About__**",
            value =(
            f"**Name : ** {guild.name}\n**ID :** {guild.id}\n"
            f"**Owner <:owner_icon:1434792926457892955> :** {guild.owner} (<@{guild.owner_id}>)\n"
            f"**Created At : ** {guild.created_at.month}/{guild.created_at.day}/{guild.created_at.year}\n"
            f"**Members :** {len(guild.members)}"
            ),
            inline =False 
            )
            embed .add_field (name ="**__Description__**",value =guild .description or "No description",inline =False )
            embed .add_field (
            name ="**__Members__**",
            value =(
            f"Members : {len(guild.members)}\n"
            f"Humans : {len([m for m in guild.members if not m.bot])}\n"
            f"Bots : {len([m for m in guild.members if m.bot])}"
            ),
            inline =False 
            )
            embed .add_field (
            name ="**__Channels__**",
            value =(
            f"Categories : {len(guild.categories)}\n"
            f"Text Channels : {len(guild.text_channels)}\n"
            f"Voice Channels : {len(guild.voice_channels)}\n"
            f"Threads : {len(guild.threads)}"
            ),
            inline =False 
            )
            embed .add_field (
            name ="__Bot Stats:__",
            value =f"Servers: `{len(self.client.guilds)}`\nUsers: `{len(self.client.users)}`\nChannels: `{channels}`",
            inline =False 
            )

            if guild .icon :
                embed .set_thumbnail (url =guild .icon .url )
            embed .timestamp =discord .utils .utcnow ()

            await idk .send (embed =embed )

        except Exception as e :
            logging .error (f"Error in on_guild_remove: {e}")




"""
: ! zvtxr4tnx._ !
    + Discord: zvtxr4tnx._
    + Community: https://dsc.gg/zvtxr4tnx._ (Truxx)
    + for any queries reach out Community or DM me.
"""
