import discord 
from discord .ext import commands 
from discord import app_commands ,Interaction 
from engine import Context 
from engine .Truxx import Truxx 
from engine .Cog import Cog 
from helpers .Tools import getConfig ,ignore_check ,blacklist_check 
from helpers import help as vhelp 
import asyncio 

color =0xFF0000 

class HelpSlash (Cog ,name ="helpslash"):
    def __init__ (self ,client :Truxx ):
        self .bot =client 

    def create_truxx_mapping (self ,mapping ):
        """Create a filtered mapping that only includes cogs from modules/truxx directories"""
        truxx_mapping ={}


        allowed_cog_classes ={
        '_general','_voice','_games','_welcome','ticket',
        '_automod','_antinuke','_music','_extra','_moderation','_giveaway',
        '_server','_tracking','_logging'
        }

        for cog ,commands in mapping .items ():
            if cog and hasattr (cog ,'__class__'):
                cog_class_name =cog .__class__ .__name__ 

                if cog_class_name in allowed_cog_classes and hasattr (cog ,'help_custom'):
                    truxx_mapping [cog ]=commands 

        return truxx_mapping 

    @app_commands .command (name ="help",description ="Shows help about the bot and commands")
    async def help_slash (self ,interaction :Interaction ):
        """Slash command version of help - shows main help menu"""
        try :

            if interaction .guild :
                data =await getConfig (interaction .guild .id )
                prefix =data ["prefix"]
            else :
                prefix =">"


            mapping ={}
            for cog in interaction .client .cogs .values ():
                if hasattr (cog ,'get_commands')and cog .get_commands ():
                    mapping [cog ]=cog .get_commands ()


            filtered =list (interaction .client .walk_commands ())
            embed =discord .Embed (
            description =f"<:red_dot:1434193793212612871> **Prefix for this server:** `{prefix}`\n"
            f"<:red_dot:1434193793212612871> **Total Commands:** `{len(filtered)}`\n"
            f"<:red_dot:1434193793212612871> **Type** `{prefix}antinuke enable` **to get started**\n\n"
            f"``` <> - Required Argument | ( ) - Optional Argument ```\n\n"
            f"**__<:Saturn:1434186279440093185> Categories__**\n"
            f"<:something:1434186427687763999> **: Welcome**\n"
            f"<:vc:1434186361010917506> **: Voice**\n"
            f"<:discotoolsxyzicon_8:1434186422121791618> **: Ticketing**\n"
            f"<:autorole:1434186370536050894> **: Autorole**\n"
            f"<:games:1434186268320858122> **: Games**\n"
            f"<:leaf:1434186402324811829> **: Logging**\n"
            f"<:discotoolsxyzicon_22:1434186273978843248> **: Tracking**\n\n"
            f"<:shield:1434186381722124289> **: Security**\n"
            f"<:automod:1434186396805103738> **: Automod**\n"
            f"<:Red_Settings:1434192338141577399> **: Utility**\n"
            f"<:microphone:1434186328408588369> **: Music**\n"
            f"<:mod:1434186433567920139> **: Moderation**\n"
            f"<:people:1434186333064007700> **: General**\n"
            f"<:fun:1434186376038977576> **: Giveaway**",
            color =0xff0000 
            )

            embed .set_author (
            name =interaction .user .name ,
            icon_url =interaction .user .display_avatar .url 
            )

            embed .set_footer (
            text =f"Requested By {interaction.user}",
            )

            embed .set_thumbnail (url =interaction .client .user .display_avatar .url )


            class FakeContext :
                def __init__ (self ,interaction ):
                    self .author =interaction .user 
                    self .guild =interaction .guild 
                    self .bot =interaction .client 
                    self .prefix ="/"
                    self .interaction =interaction 

            fake_ctx =FakeContext (interaction )


            mapping ={}
            for cog in self .bot .cogs .values ():
                if cog .get_commands ():
                    mapping [cog ]=cog .get_commands ()


            filtered_mapping =self .create_truxx_mapping (mapping )


            view =vhelp .View (mapping =filtered_mapping ,
            ctx =fake_ctx ,
            homeembed =embed ,
            ui =0 )


            await interaction .response .send_message (embed =embed ,view =view )

        except Exception as e :
            print (f"Error in slash help command: {e}")
            if not interaction .response .is_done ():
                await interaction .response .send_message (f"An error occurred: {str(e)}",ephemeral =True )
            else :
                await interaction .followup .send (f"An error occurred: {str(e)}",ephemeral =True )

async def setup (client ):
    await client .add_cog (HelpSlash (client ))

"""
: ! zvtxr4tnx._ !
    + Discord: zvtxr4tnx._
    + Community: https://dsc.gg/zvtxr4tnx._ (Truxx)
    + for any queries reach out Community or DM me.
"""

"""
: ! zvtxr4tnx._ !
    + Discord: zvtxr4tnx._
    + Community: https://dsc.gg/zvtxr4tnx._ (Truxx)
    + for any queries reach out Community or DM me.
"""