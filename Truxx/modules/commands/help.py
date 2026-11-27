import discord 
from discord .ext import commands 
from discord import app_commands ,Interaction 
from difflib import get_close_matches 
from contextlib import suppress 
from engine import Context 
from engine .Truxx import Truxx 
from engine .Cog import Cog 
from helpers .Tools import getConfig 
from itertools import chain 
import json 
from helpers import help as vhelp 
from helpers import Paginator ,DescriptionEmbedPaginator ,FieldPagePaginator ,TextPaginator 
import asyncio 
from helpers .config import serverLink 
from helpers .Tools import *

color =0xFF0000 
client =Truxx ()

class HelpCommand (commands .HelpCommand ):

  async def send_ignore_message (self ,ctx ,ignore_type :str ):

    if ignore_type =="channel":
      await ctx .reply (f"This channel is ignored.",mention_author =False )
    elif ignore_type =="command":
      await ctx .reply (f"{ctx.author.mention} This Command, Channel, or You have been ignored here.",delete_after =6 )
    elif ignore_type =="user":
      await ctx .reply (f"You are ignored.",mention_author =False )

  async def on_help_command_error (self ,ctx ,error ):
    if isinstance (error ,commands .CommandNotFound ):
      embed =discord .Embed (
      color =0xFF0000 ,
      description =f"No command or category named `{ctx.invoked_with}` found."
      )
      embed .set_author (name ="Command Not Found",icon_url =ctx .bot .user .avatar .url )
      embed .set_footer (text =f"Use {ctx.prefix}help to see all commands")
      await ctx .reply (embed =embed ,delete_after =10 )
    else :

      await ctx .reply ("An error occurred while processing the help command.",delete_after =10 )

  async def command_not_found (self ,string :str )->str :
    return f"No command called `{string}` found."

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

  async def send_bot_help (self ,mapping ):
    ctx =self .context 
    check_ignore =await ignore_check ().predicate (ctx )
    check_blacklist =await blacklist_check ().predicate (ctx )

    if not check_blacklist :
      return 

    if not check_ignore :
      await self .send_ignore_message (ctx ,"command")
      return 


    filtered_mapping =self .create_truxx_mapping (mapping )

    data =await getConfig (self .context .guild .id )
    prefix =data ["prefix"]
    filtered =await self .filter_commands (self .context .bot .walk_commands (),
    sort =True )
    slash =len ([
    cmd for cmd in self .context .bot .tree .get_commands ()
    if isinstance (cmd ,app_commands .Command )
    ])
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
    name =self .context .author .name ,
    icon_url =self .context .author .display_avatar .url 
    )

    embed .set_footer (
    text =f"Requested By {self.context.author}",
    )

    embed .set_thumbnail (url =self .context .bot .user .display_avatar .url )
    view =vhelp .View (mapping =filtered_mapping ,
    ctx =self .context ,
    homeembed =embed ,
    ui =0 )
    await self .context .reply (embed =embed ,view =view )

  async def send_command_help (self ,command ):
    ctx =self .context 
    check_ignore =await ignore_check ().predicate (ctx )
    check_blacklist =await blacklist_check ().predicate (ctx )

    if not check_blacklist :
      return 

    if not check_ignore :
      self .send_ignore_message (ctx ,"command")
      return 

    description =command .description or command .help or 'No Help Provided...'
    alias =' | '.join (command .aliases )if command .aliases else command .name 
    
    embed =discord .Embed (
    description =f"""```[] = Optional Argument\n<> = Required Argument\nDo NOT type these when using commands!```\n> {description}\n\n**Aliases:**\n``{alias}``\n**Usage:**\n``{self.context.prefix}{command.qualified_name} {command.signature}``""",
    color =0xFF0000 )
    embed .set_footer (
    text =f"Req By {self.context.author.display_name}",
    icon_url =self .context .author .display_avatar .url 
    )
    await self .context .reply (embed =embed ,mention_author =False )

  def get_command_signature (self ,command :commands .Command )->str :
    parent =command .full_parent_name 
    if len (command .aliases )>0 :
      aliases =' | '.join (command .aliases )
      fmt =f'[{command.name} | {aliases}]'
      if parent :
        fmt =f'{parent}'
      alias =f'[{command.name} | {aliases}]'
    else :
      alias =command .name if not parent else f'{parent} {command.name}'
    return f'{alias} {command.signature}'

  def common_command_formatting (self ,embed_like ,command ):
    embed_like .title =self .get_command_signature (command )
    if command .description :
      embed_like .description =f'{command.description}\n\n{command.help}'
    else :
      embed_like .description =command .help or 'No help found...'

  async def send_group_help (self ,group ):
    ctx =self .context 
    check_ignore =await ignore_check ().predicate (ctx )
    check_blacklist =await blacklist_check ().predicate (ctx )

    if not check_blacklist :
      return 

    if not check_ignore :
      await self .send_ignore_message (ctx ,"command")
      return 

    entries =[
    (
    f"➜ `{self.context.prefix}{cmd.qualified_name}`\n",
    f"{cmd.description or cmd.short_doc or 'No description provided...'}\n\u200b"
    )
    for cmd in group .commands 
    ]

    count =len (group .commands )

    paginator =Paginator (source =FieldPagePaginator (
    entries =entries ,
    title =f"{group.qualified_name.title()} [{count}]",
    description ="< > Duty | [ ] Optional\n",
    color =color ,
    per_page =4 ),
    ctx =self .context )
    await paginator .paginate ()

  async def send_cog_help (self ,cog ):
    ctx =self .context 
    check_ignore =await ignore_check ().predicate (ctx )
    check_blacklist =await blacklist_check ().predicate (ctx )

    if not check_blacklist :
      return 

    if not check_ignore :
      await self .send_ignore_message (ctx ,"command")
      return 

    entries =[(
    f"➜ `{self.context.prefix}{cmd.qualified_name}`",
    f"{cmd.description or cmd.short_doc or 'No description provided...'}\n\u200b"
    )for cmd in cog .get_commands ()]
    paginator =Paginator (source =FieldPagePaginator (
    entries =entries ,
    title =f"{cog.qualified_name.title()} ({len(cog.get_commands())})",
    description ="< > Duty | [ ] Optional\n\n",
    color =color ,
    per_page =4 ),
    ctx =self .context )
    await paginator .paginate ()

class Help (Cog ,name ="help"):

  def __init__ (self ,client :Truxx ):
    self .bot =client 
    self ._original_help_command =client .help_command 
    attributes ={
    'name':"help",
    'aliases':['h'],
    'cooldown':commands .CooldownMapping .from_cooldown (1 ,5 ,commands .BucketType .user ),
    'help':'Shows help about bot, a command or a category'
    }
    client .help_command =HelpCommand (command_attrs =attributes )
    client .help_command .cog =self 

  async def cog_unload (self ):
    self .help_command =self ._original_help_command 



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