import discord 
from discord .utils import *
from engine import Truxx ,Cog 
from helpers .Tools import getConfig 
from helpers .config import BotName ,serverLink 
from discord .ext import commands 

class Autorole (Cog ):
    def __init__ (self ,bot :Truxx ):
        self .bot =bot 

    @commands .Cog .listener (name ="on_guild_join")
    async def send_msg_to_adder (self ,guild :discord .Guild ):
        data =await getConfig (guild .id )
        prefix =data .get ("prefix","!")

        async for entry in guild .audit_logs (limit =3 ):
            if entry .action ==discord .AuditLogAction .bot_add :
                embed =discord .Embed (
                description =(
                f"<:Saturn:1434186279440093185> **Thanks for adding {BotName}!**\n\n"
                f"<a:GC_z_icon_rightarrow:1434821255235895316> My default prefix is `{prefix}`\n"
                f"<a:GC_z_icon_rightarrow:1434821255235895316> Use `{prefix}help` to see a list of commands\n"
                f"<a:GC_z_icon_rightarrow:1434821255235895316> For detailed guides, FAQ, and information, visit our "
                f"links below:\n"
                f"🔗 [Invite Me](https://discord.com/oauth2/authorize?client_id=1372468860435042344&permissions=8&integration_type=0&scope=bot+applications.commands) "
                f"| [Visit Website](https://dsc.gg/zvtxr4tnx._) "
                f"| [Support Server](https://dsc.gg/zvtxr4tnx._)"
                ),
                color =0x0d0d0e 
                )

                avatar_url =entry .user .avatar .url if entry .user .avatar else entry .user .default_avatar .url 
                embed .set_thumbnail (url =avatar_url )

                if guild .icon :
                    embed .set_author (name =guild .name ,icon_url =guild .icon .url )
                else :
                    embed .set_author (name =guild .name )

                try :
                    await entry .user .send (embed =embed )
                except Exception as e :
                    print (f"Failed to send welcome message: {e}")
"""
: ! zvtxr4tnx._ !
    + Discord: zvtxr4tnx._
    + Community: https://dsc.gg/zvtxr4tnx._ (Truxx)
    + for any queries reach out Community or DM me.
"""
