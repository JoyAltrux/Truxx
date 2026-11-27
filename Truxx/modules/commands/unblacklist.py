import discord 

from discord .ext import commands 

import aiosqlite 

class Unblacklist (commands .Cog ):

    def __init__ (self ,bot ):

        self .bot =bot 

        self .db_path ="db/block.db"

    @commands .command (name ="unblacklist")

    @commands .is_owner ()

    async def unblacklist (self ,ctx ,guild_id :int ):

        """Unblacklist a guild by ID. Owner-only."""

        async with aiosqlite .connect (self .db_path )as db :

            await db .execute ("DELETE FROM guild_blacklist WHERE guild_id = ?",(guild_id ,))

            changes =db .total_changes 

            await db .commit ()

        if changes :

            await ctx .send (f"<:enabled1:1434192238837239920> Unblacklisted guild with ID: `{guild_id}`")

        else :

            await ctx .send (f"<:disabled:1434192223674699826> No blacklisted guild found with ID: `{guild_id}`")

async def setup (bot ):

    await bot .add_cog (Unblacklist (bot ))
"""
: ! zvtxr4tnx._ !
    + Discord: zvtxr4tnx._
    + Community: https://dsc.gg/zvtxr4tnx._ (Truxx)
    + for any queries reach out Community or DM me.
"""
