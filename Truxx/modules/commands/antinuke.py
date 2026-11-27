import discord 
from discord .ext import commands 
import aiosqlite 
import asyncio 
from helpers .Tools import *


DEFAULT_LIMITS ={
'ban':3 ,
'kick':3 ,
'channel_create':2 ,
'channel_delete':1 ,
'channel_update':5 ,
'role_create':3 ,
'role_delete':2 ,
'role_update':5 ,
'member_update':5 ,
'guild_update':2 ,
'webhook_create':2 ,
'webhook_delete':2 ,
'webhook_update':3 ,
'integration':2 ,
'prune':1 
}

TIME_WINDOW =60 


class Antinuke (commands .Cog ):
  def __init__ (self ,bot ):
    self .bot =bot 
    self .bot .loop .create_task (self .initialize_db ())

  async def initialize_db (self ):
    self .db =await aiosqlite .connect ('db/anti.db')
    await self .db .execute ('''
        CREATE TABLE IF NOT EXISTS antinuke (
            guild_id INTEGER PRIMARY KEY,
            status BOOLEAN
        )
    ''')
    await self .db .execute ('''
        CREATE TABLE IF NOT EXISTS limit_settings (
            guild_id INTEGER,
            action_type TEXT,
            action_limit INTEGER,
            time_window INTEGER,
            PRIMARY KEY (guild_id, action_type)
        )
    ''')
    await self .db .execute ('''
        CREATE TABLE IF NOT EXISTS extraowners (
            guild_id INTEGER,
            owner_id INTEGER,
            PRIMARY KEY (guild_id, owner_id)
        )
    ''')
    await self .db .execute ('''
        CREATE TABLE IF NOT EXISTS whitelisted_users (
            guild_id INTEGER,
            user_id INTEGER,
            ban BOOLEAN DEFAULT 0,
            kick BOOLEAN DEFAULT 0,
            chdl BOOLEAN DEFAULT 0,
            chcr BOOLEAN DEFAULT 0,
            chup BOOLEAN DEFAULT 0,
            meneve BOOLEAN DEFAULT 0,
            rlcr BOOLEAN DEFAULT 0,
            rldl BOOLEAN DEFAULT 0,
            rlup BOOLEAN DEFAULT 0,
            mngweb BOOLEAN DEFAULT 0,
            prune BOOLEAN DEFAULT 0,
            PRIMARY KEY (guild_id, user_id)
        )
    ''')
    await self .db .commit ()


  async def enable_limit_settings (self ,guild_id ):
    default_limits =DEFAULT_LIMITS 
    for action ,limit in default_limits .items ():
      await self .db .execute ('INSERT OR REPLACE INTO limit_settings (guild_id, action_type, action_limit, time_window) VALUES (?, ?, ?, ?)',(guild_id ,action ,limit ,TIME_WINDOW ))
    await self .db .commit ()

  async def disable_limit_settings (self ,guild_id ):
    await self .db .execute ('DELETE FROM limit_settings WHERE guild_id = ?',(guild_id ,))
    await self .db .commit ()


  @commands .hybrid_command (name ='antinuke',aliases =['antiwizz','anti'],help ="Enables/Disables Anti-Nuke Module in the server")

  @blacklist_check ()
  @ignore_check ()
  @commands .cooldown (1 ,4 ,commands .BucketType .user )
  @commands .max_concurrency (1 ,per =commands .BucketType .default ,wait =False )
  @commands .guild_only ()
  @commands .has_permissions (administrator =True )
  async def antinuke (self ,ctx ,option :str =None ):
    guild_id =ctx .guild .id 
    pre =ctx .prefix 

    async with self .db .execute ('SELECT status FROM antinuke WHERE guild_id = ?',(guild_id ,))as cursor :
      row =await cursor .fetchone ()

    async with self .db .execute (
    "SELECT owner_id FROM extraowners WHERE guild_id = ? AND owner_id = ?",
    (ctx .guild .id ,ctx .author .id )
    )as cursor :
            check =await cursor .fetchone ()

    is_owner =ctx .author .id ==ctx .guild .owner_id 
    if not is_owner and not check :
      embed =discord .Embed (title ="<:disabled:1434192223674699826> | Access Denied",
      color =0xFF0000 ,
      description ="Only Server Owner or Extra Owner can Run this Command!"
      )
      return await ctx .send (embed =embed )

    is_activated =row [0 ]if row else False 

    if option is None :
      embed =discord .Embed (
      title ='__**Antinuke**__',
      description ="Boost your server security with Antinuke! It automatically bans any admins involved in suspicious activities, ensuring the safety of your whitelisted members. Strengthen your defenses – activate Antinuke today!",
      color =0xFF0000 
      )
      embed .add_field (name ='__**Antinuke Enable**__',value =f'To Enable Antinuke, Use - `{pre}antinuke enable`')
      embed .add_field (name ='__**Antinuke Disable**__',value =f'To Disable Antinuke, Use - `{pre}antinuke disable`')


      embed .set_thumbnail (url =self .bot .user .avatar .url )
      await ctx .send (embed =embed )

    elif option .lower ()=='enable':
      if is_activated :
        embed =discord .Embed (
        description =f'**{ctx.guild.name} Security Settings**\n\nAntinuke is already **enabled**.\n\nTo disable it, use `{pre}antinuke disable`.',
        color =0xFF0000 
        )
        embed .set_thumbnail (url =self .bot .user .avatar .url )
        await ctx .send (embed =embed )
      else :

        setup_embed =discord .Embed (
        title ="Antinuke Setup",
        description ="<a:loading:1434783115649220658> | Initializing Quick Setup!",
        color =0xFF0000 
        )
        setup_message =await ctx .send (embed =setup_embed )


        if not ctx .guild .me .guild_permissions .administrator :
          setup_embed .description +="\n<:danger:1434776129884913705> | Setup failed: Missing **Administrator** permission."
          await setup_message .edit (embed =setup_embed )
          return 

        await asyncio .sleep (1 )
        setup_embed .description +="\n<a:loading:1434783115649220658> Checking Truxx-bot's role position for optimal configuration..."
        await setup_message .edit (embed =setup_embed )

        await asyncio .sleep (1 )
        setup_embed .description +="\n<a:loading:1434783115649220658> | Crafting and configuring the Truxx Unstoppable Power role..."
        await setup_message .edit (embed =setup_embed )

        try :
          role =await ctx .guild .create_role (
          name ="Truxx Unstoppable Power",
          color =0x0ba7ff ,
          permissions =discord .Permissions (administrator =True ),
          hoist =False ,
          mentionable =False ,
          reason ="Antinuke setup Role Creation"
          )
          await ctx .guild .me .add_roles (role )
        except discord .Forbidden :
          setup_embed .description +="\n<:danger:1434776129884913705> | Setup failed: Insufficient permissions to create role."
          await setup_message .edit (embed =setup_embed )
          return 
        except discord .HTTPException as e :
          setup_embed .description +=f"\n<:danger:1434776129884913705> | Setup failed: HTTPException: {e}\nCheck Guild **Audit Logs**."
          await setup_message .edit (embed =setup_embed )
          return 

        await asyncio .sleep (1 )
        setup_embed .description +="\n<a:loading:1434783115649220658> Ensuring precise placement of the Truxx Unstoppable Power role..."
        await setup_message .edit (embed =setup_embed )
        try :
          await ctx .guild .edit_role_positions (positions ={role :1 })
        except discord .Forbidden :
          setup_embed .description +="\n<:danger:1434776129884913705> | Setup failed: Insufficient permissions to move role."
          await setup_message .edit (embed =setup_embed )
          return 
        except discord .HTTPException as e :
          setup_embed .description +=f"\n<:danger:1434776129884913705> | Setup failed: HTTPException: {e}."
          await setup_message .edit (embed =setup_embed )
          return 

        await asyncio .sleep (1 )
        setup_embed .description +="\n<a:loading:1434783115649220658> | Safeguarding your changes..."
        await setup_message .edit (embed =setup_embed )

        await asyncio .sleep (1 )
        setup_embed .description +="\n<a:loading:1434783115649220658> | Activating the Antinuke Modules for enhanced security...!!"
        await setup_message .edit (embed =setup_embed )

        await self .db .execute ('INSERT OR REPLACE INTO antinuke (guild_id, status) VALUES (?, ?)',(guild_id ,True ))
        await self .db .commit ()


        await self .enable_limit_settings (guild_id )


        try :
            from modules .antinuke .database_migration import migrate_whitelist_table 
            await migrate_whitelist_table ()
        except Exception as e :
            print (f"Database migration warning: {e}")

        await asyncio .sleep (1 )
        await setup_message .delete ()

        embed =discord .Embed (
        description ="<:enabled1:1434192238837239920> __Loaded Antinuke Process__\n\n**Protected Actions:**\n<:red_dot:1434193793212612871> Anti Ban\n<:red_dot:1434193793212612871> Anti Kick\n<:red_dot:1434193793212612871> Anti Unban\n<:red_dot:1434193793212612871> Anti Role Create/Delete/Update\n<:red_dot:1434193793212612871> Anti Channel Create/Delete/Update\n<:red_dot:1434193793212612871> Anti Webhook Create/Update/Delete\n<:red_dot:1434193793212612871> Anti Sticker Create/Delete/Update\n<:red_dot:1434193793212612871> Anti Everyone/Here\n<:red_dot:1434193793212612871> Anti Server Update\n<:red_dot:1434193793212612871> Anti Bot Add\n<:red_dot:1434193793212612871> Anti Vanity Steal\n\n-# Note: To ensure the Anti-Nuke Module works properly, move my role to the top of the roles list.",
        color =0xFF0000 
        )
        embed .set_thumbnail (url =self .bot .user .avatar .url )

        await ctx .send (embed =embed )

    elif option .lower ()=='disable':
      if not is_activated :
        embed =discord .Embed (
        description =f'**{ctx.guild.name} Security Settings**\n\nAntinuke is already **disabled**.\n\nTo enable Antinuke, use `{pre}antinuke enable`.',
        color =0xFF0000 
        )
        embed .set_thumbnail (url =self .bot .user .avatar .url )
      else :
        await self .db .execute ('DELETE FROM antinuke WHERE guild_id = ?',(guild_id ,))
        await self .db .commit ()


        await self .disable_limit_settings (guild_id )

        embed =discord .Embed (
        description =f'**{ctx.guild.name} Security Settings**\n\nAntinuke has been successfully **disabled**.\n\nTo enable Antinuke, use `{pre}antinuke enable`.',
        color =0xFF0000 
        )
        embed .set_thumbnail (url =self .bot .user .avatar .url )
      await ctx .send (embed =embed )
    else :
      embed =discord .Embed (
      description ='Invalid option. Please use `enable` or `disable`.',
      color =0xFF0000 
      )
      await ctx .send (embed =embed )


  @commands .Cog .listener ()
  async def on_interaction (self ,interaction :discord .Interaction ):
    if interaction .data .get ('custom_id')=='show_punishment':

      embed =discord .Embed (
      title ="Punishment Types for Changes Made by Unwhitelisted Admins/Mods",
      description =(
      "**Anti Ban:** Ban\n"
      "**Anti Kick:** Ban\n"
      "**Anti Bot:** Ban the bot Inviter\n"
      "**Anti Channel Create/Delete/Update:** Ban\n"
      "**Anti Everyone/Here:** Remove the message & 1 hour timeout\n"
      "**Anti Role Create/Delete/Update:** Ban\n"
      "**Anti Member Update:** Ban\n"
      "**Anti Guild Update:** Ban\n"
      "**Anti Integration:** Ban\n"
      "**Anti Webhook Create/Delete/Update:** Ban\n"
      "**Anti Prune:** Ban\n"
      "**Auto Recovery:** Automatically recover damaged channels, roles, and settings\n\n"
      "Note: In the case of member updates, action will be taken only if the role contains dangerous permissions such as Ban Members, Administrator, Manage Guild, Manage Channels, Manage Roles, Manage Webhooks, or Mention Everyone"
      ),
      color =0xFF0000 
      )
      embed .set_footer (text ="These punishment types are fixed and assigned as required to ensure guild security/protection",icon_url =self .bot .user .avatar .url )
      await interaction .response .send_message (embed =embed ,ephemeral =True )

async def setup (bot ):
  await bot .add_cog (Antinuke (bot ))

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
