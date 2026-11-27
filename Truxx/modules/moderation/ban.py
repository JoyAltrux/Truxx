import discord 
from discord .ext import commands 
from discord import ui 
from helpers .Tools import *

class BanView (ui .View ):
    def __init__ (self ,user ,author ):
        super ().__init__ (timeout =120 )
        self .user =user 
        self .author =author 
        self .message =None 
        self .color =discord .Color .from_rgb (0 ,0 ,0 )

    async def interaction_check (self ,interaction :discord .Interaction )->bool :
        if interaction .user !=self .author :
            await interaction .response .send_message ("You are not allowed to interact with this!",ephemeral =True )
            return False 
        return True 

    async def on_timeout (self ):
        for item in self .children :
            item .disabled =True 
        if self .message :
            try :
                await self .message .edit (view =self )
            except Exception as e :
                pass 

    @ui .button (label ="Unban",style =discord .ButtonStyle .success )
    async def unban (self ,interaction :discord .Interaction ,button :discord .ui .Button ):
        modal =ReasonModal (user =self .user ,author =self .author ,view =self )
        await interaction .response .send_modal (modal )

    @ui .button (style =discord .ButtonStyle .gray ,emoji ="<:red_dustbin:1434776919676686447>")
    async def delete (self ,interaction :discord .Interaction ,button :discord .ui .Button ):
        await interaction .message .delete ()

class AlreadyBannedView (ui .View ):
    def __init__ (self ,user ,author ):
        super ().__init__ (timeout =120 )
        self .user =user 
        self .author =author 
        self .message =None 

    async def interaction_check (self ,interaction :discord .Interaction )->bool :
        if interaction .user !=self .author :
            await interaction .response .send_message ("You are not allowed to interact with this!",ephemeral =True )
            return False 
        return True 

    async def on_timeout (self ):
        for item in self .children :
            item .disabled =True 
        if self .message :
            await self .message .edit (view =self )

    @ui .button (label ="Unban",style =discord .ButtonStyle .success )
    async def unban (self ,interaction :discord .Interaction ,button :discord .ui .Button ):
        modal =ReasonModal (user =self .user ,author =self .author ,view =self )
        await interaction .response .send_modal (modal )

    @ui .button (style =discord .ButtonStyle .gray ,emoji ="<:red_dustbin:1434776919676686447>")
    async def delete (self ,interaction :discord .Interaction ,button :discord .ui .Button ):
        await interaction .message .delete ()

class ReasonModal (ui .Modal ):
    def __init__ (self ,user ,author ,view ):
        super ().__init__ (title ="Unban Reason")
        self .user =user 
        self .author =author 
        self .view =view 
        self .reason_input =ui .TextInput (label ="Reason for Unbanning",placeholder ="Provide a reason to unban or leave it blank for no reason.",required =False ,max_length =2000 ,style =discord .TextStyle .paragraph )
        self .add_item (self .reason_input )

    async def on_submit (self ,interaction :discord .Interaction ):
        reason =self .reason_input .value or "No reason provided"
        try :
            await self .user .send (f"<:enabled1:1434192238837239920> You have been Unbanned from **{self.author.guild.name}** by **{self.author}**. Reason: {reason or 'No reason provided'}")
            dm_status ="Yes"
        except discord .Forbidden :
            dm_status ="No"
        except discord .HTTPException :
            dm_status ="No"

        embed =discord .Embed (description =f"**<:icon_teams:1434791647471997011> Target User:** [{self.user}](https://discord.com/users/{self.user.id})\n@ **User Mention:** {self.user.mention}\n**<:enabled1:1434192238837239920> DM Sent:** {dm_status}\n**<:danger:1434776129884913705> Reason:** {reason}",color =0xFF0000 )
        embed .set_author (name =f"Successfully Unbanned {self.user.name}",icon_url =self .user .avatar .url if self .user .avatar else self .user .default_avatar .url )
        embed .add_field (name ="<:bot_icon_red:1434786387705729175> Moderator:",value =interaction .user .mention ,inline =False )
        embed .set_footer (text =f"Requested by {self.author}",icon_url =self .author .avatar .url if self .author .avatar else self .author .default_avatar .url )
        embed .timestamp =discord .utils .utcnow ()

        try :
            await interaction .guild .unban (self .user ,reason =f"Unban requested by {self.author}")

        except discord .NotFound :
            pass 
        except discord .Forbidden :
            pass 
        except discord .HTTPException :
            pass 

        try :
            await interaction .response .edit_message (embed =embed ,view =self .view )
            for item in self .view .children :
                item .disabled =True 
                await interaction .message .edit (view =self .view )
        except discord .NotFound :
            pass 
        except discord .Forbidden :
            pass 
        except discord .HTTPException :
            pass 



class Ban (commands .Cog ):
    def __init__ (self ,bot ):
        self .bot =bot 
        self .color =discord .Color .from_rgb (0 ,0 ,0 )

    def get_user_avatar (self ,user ):
        return user .avatar .url if user .avatar else user .default_avatar .url 

    @commands .hybrid_command (
    name ="ban",
    help ="Bans a user from the Server",
    usage ="ban <member>",
    aliases =["fuckban","hackban"])
    @blacklist_check ()
    @ignore_check ()
    @top_check ()
    @commands .cooldown (1 ,10 ,commands .BucketType .member )
    @commands .max_concurrency (1 ,per =commands .BucketType .default ,wait =False )
    @commands .guild_only ()
    @commands .has_permissions (ban_members =True )
    @commands .bot_has_permissions (ban_members =True )
    async def ban (self ,ctx ,user :discord .User ,*,reason =None ):

        member =ctx .guild .get_member (user .id )
        if not member :
            try :
                user =await self .bot .fetch_user (user .id )
            except discord .NotFound :
                await ctx .send (f"User with ID {user.id} not found.")
                return 

        bans =[entry async for entry in ctx .guild .bans ()]
        if any (ban_entry .user .id ==user .id for ban_entry in bans ):
            embed =discord .Embed (description =f"**Requested User is already banned in this server.**",color =self .color )
            embed .add_field (name ="__Unban__:",value ="Click on the `Unban` button to unban the mentioned user.")
            embed .set_author (name =f"{user.name} is Already Banned!",icon_url =self .get_user_avatar (user ))
            embed .set_footer (text =f"Requested by {ctx.author}",icon_url =self .get_user_avatar (ctx .author ))
            view =AlreadyBannedView (user =user ,author =ctx .author )
            message =await ctx .send (embed =embed ,view =view )
            view .message =message 
            return 

        if member ==ctx .guild .owner :
            error =discord .Embed (color =self .color ,description ="I can't ban the Server Owner!")
            error .set_author (name ="Error Banning User",icon_url ="https://i.ibb.co/TxtQNnyH/2400e46b-9674-4142-b2dc-73244e769c3b.png")
            error .set_footer (text =f"Requested by {ctx.author}",icon_url =self .get_user_avatar (ctx .author ))
            return 

        if isinstance (member ,discord .Member )and member .top_role >=ctx .guild .me .top_role :
            error =discord .Embed (color =self .color ,description ="I can't ban a user with a higher or equal role!")
            error .set_footer (text =f"Requested by {ctx.author}",icon_url =self .get_user_avatar (ctx .author ))
            error .set_author (name ="Error Banning User",icon_url ="https://i.ibb.co/TxtQNnyH/2400e46b-9674-4142-b2dc-73244e769c3b.png")
            return 

        if isinstance (member ,discord .Member ):
            if ctx .author !=ctx .guild .owner :
                if member .top_role >=ctx .author .top_role :
                    error =discord .Embed (color =self .color ,description ="You can't ban a user with a higher or equal role!")
                    error .set_footer (text =f"Requested by {ctx.author}",icon_url =self .get_user_avatar (ctx .author ))
                    error .set_author (name ="Error Banning User",icon_url ="https://i.ibb.co/TxtQNnyH/2400e46b-9674-4142-b2dc-73244e769c3b.png")
                    return 

        try :
            await user .send (f"<:danger:1434776129884913705> You have been banned from **{ctx.guild.name}** by **{ctx.author}**. Reason: {reason or 'No reason provided'}")
            dm_status ="Yes"
        except discord .Forbidden :
            dm_status ="No"
        except discord .HTTPException :
            dm_status ="No"

        await ctx .guild .ban (user ,reason =f"Ban requested by {ctx.author} for reason: {reason or 'No reason provided'}")

        reasonn =reason or "No reason provided"
        embed =discord .Embed (description =f"**<:icon_teams:1434791647471997011> Target User:** [{user}](https://discord.com/users/{user.id})\n**@ User Mention:** {user.mention}\n**<:enabled1:1434192238837239920> DM Sent:** {dm_status}\n**<:danger:1434776129884913705> Reason:** {reasonn}",color =self .color )
        embed .set_author (name =f"Successfully Banned {user.name}",icon_url =self .get_user_avatar (user ))
        embed .add_field (name ="<:bot_icon_red:1434786387705729175> Moderator:",value =ctx .author .mention ,inline =False )
        embed .set_footer (text =f"Requested by {ctx.author}",icon_url =self .get_user_avatar (ctx .author ))
        embed .timestamp =discord .utils .utcnow ()

        view =BanView (user =user ,author =ctx .author )
        message =await ctx .send (embed =embed ,view =view )
        view .message =message 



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
