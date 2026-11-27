import discord 
from discord .ext import commands 


class _general (commands .Cog ):
    def __init__ (self ,bot ):
        self .bot =bot 

    """General commands"""

    def help_custom (self ):
              emoji ='<:people:1434186333064007700>'
              label ="General Commands"
              description =""
              return emoji ,label ,description 

    @commands .group ()
    async def __General__ (self ,ctx :commands .Context ):
        """`status` , `afk` , `avatar` , `banner` , `servericon` , `membercount` , `poll` , `hack` , `token` , `users` , `wizz` , `urban` , `rickroll` , `hash` , `snipe` , `users` , `list boosters` , `list inrole` , `list emojis` , `list bots` , `list admins` , `list invoice` , `list mods` , `list early` , `list activedeveloper` , `list createpos` , `list roles` , `calc`"""
"""
: ! zvtxr4tnx._ !
    + Discord: zvtxr4tnx._
    + Community: https://dsc.gg/zvtxr4tnx._ (Truxx)
    + for any queries reach out Community or DM me.
"""
