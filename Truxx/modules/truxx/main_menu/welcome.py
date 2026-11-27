import discord 
from discord .ext import commands 


class _welcome (commands .Cog ):
    def __init__ (self ,bot ):
        self .bot =bot 

    """Welcome commands"""

    def help_custom (self ):
                      emoji ='<:something:1434186427687763999>'
                      label ="Welcome Commands"
                      description =""
                      return emoji ,label ,description 

    @commands .group ()
    async def __Welcomer__ (self ,ctx :commands .Context ):
        """`greet setup` , `greet reset`, `greet channel` , `greet edit` , `greet test` , `greet config` , `greet autodeletete` , `greet`"""
"""
: ! zvtxr4tnx._ !
    + Discord: zvtxr4tnx._
    + Community: https://dsc.gg/zvtxr4tnx._ (Truxx)
    + for any queries reach out Community or DM me.
"""
