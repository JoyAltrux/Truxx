import discord 

from discord .ext import commands 

class _Backup (commands .Cog ):

    def __init__ (self ,bot ):

        self .bot =bot 

    """Backup commands"""



    def help_custom (self ):

        emoji ='<:red_cloud:880156163222683678>'

        label ="Backup Commands"

        description =""

        return emoji ,label ,description 

    @commands .group ()

    async def __Backup__ (self ,ctx :commands .Context ):

        """`backup` , `backup create` , `backup list` , `backup delete` , `backup info` , `backup transfer` , `backup preview` , `backup export` , `backup import` , `backup verify` , `backup stats` , `backup load`"""

        if ctx .invoked_subcommand is None :

            await ctx .send_help (ctx .command )
"""
: ! zvtxr4tnx._ !
    + Discord: zvtxr4tnx._
    + Community: https://dsc.gg/zvtxr4tnx._ (Truxx)
    + for any queries reach out Community or DM me.
"""
