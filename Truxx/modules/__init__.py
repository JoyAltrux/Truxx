from __future__ import annotations 
from engine import Truxx 
from colorama import Fore ,Style ,init 
import asyncio 
import traceback 


init (autoreset =True )


from .commands .help import Help 
from .commands .helpslash import HelpSlash 
from .commands .general import General 
from .commands .tracking import TrackingCog 
from .commands .unblacklist import Unblacklist 
from .commands .music import Music 
from .commands .automod import Automod 
from .commands .welcomer import Welcomer 

from .commands .extra import Extra 
from .commands .owner import Owner 
from .commands .voice import Voice 
from .commands .afk import afk 
from .commands .discordlogging import Logging 
from .commands .Media import Media 
from .commands .Invc import Invcrole 
from .commands .giveaway import Giveaway 
from .commands .Embed import Embed 
from .commands .steal import Steal 
from .commands .ticket import AdvancedTicketSystem 
from .commands .timer import Timer 
from .commands .blacklist import Blacklist 
from .commands .block import Block 
from .commands .nightmode import Nightmode 
from .commands .owner import Badges 
from .commands .autoresponder import AutoResponder 
from .commands .autorole import AutoRole 
from .commands .antinuke import Antinuke 
from .commands .extraown import Extraowner 
from .commands .anti_wl import Whitelist 
from .commands .anti_unwl import Unwhitelist 
from .commands .slots import Slots 
from .commands .blackjack import Blackjack 
from .commands .autoreact import AutoReaction 
from .commands .stats import Stats 
from .commands .emergency import Emergency 
from .commands .notify import NotifCommands 
from .commands .status import Status 
from .commands .np import NoPrefix 
from .commands .filters import FilterCog 
from .commands .owner2 import Global 




from .events .autoblacklist import AutoBlacklist 
from .events .Errors import Errors 
from .events .on_guild import Guild 
from .events .autorole import Autorole2 
from .events .auto import Autorole 
from .events .greet2 import greet 
from .events .mention import Mention 
from .events .autoreact import AutoReactListener 
from .events .ship import Ship 




from .truxx .main_menu .general import _general 
from .truxx .main_menu .voice import _voice 
from .truxx .main_menu .games import _games 
from .truxx .main_menu .welcome import _welcome 
from .truxx .main_menu .ticket import ticket 


from .truxx .extra_menu .antinuke import _antinuke 
from .truxx .extra_menu .automod import _automod 
from .truxx .extra_menu .music import _music 
from .truxx .extra_menu .extra import _extra 

from .truxx .extra_menu .giveaway import _giveaway 
from .truxx .extra_menu .moderation import _moderation 
from .truxx .extra_menu .server import _server 
from .truxx .extra_menu .tracking import _tracking 
from .truxx .extra_menu .logging import _logging 
from .truxx .extra_menu .counting import _counting 
from .truxx .extra_menu .crew import _crew 
from .truxx .extra_menu .ignore import _ignore 

from .antinuke .anti_member_update import AntiMemberUpdate 
from .antinuke .antiban import AntiBan 
from .antinuke .antibotadd import AntiBotAdd 
from .antinuke .antichcr import AntiChannelCreate 
from .antinuke .antichdl import AntiChannelDelete 
from .antinuke .antichup import AntiChannelUpdate 
from .antinuke .antieveryone import AntiEveryone 
from .antinuke .antiguild import AntiGuildUpdate 
from .antinuke .antiIntegration import AntiIntegration 
from .antinuke .antikick import AntiKick 
from .antinuke .antiprune import AntiPrune 
from .antinuke .antirlcr import AntiRoleCreate 
from .antinuke .antirldl import AntiRoleDelete 
from .antinuke .antirlup import AntiRoleUpdate 
from .antinuke .antiwebhook import AntiWebhookUpdate 
from .antinuke .antiwebhookcr import AntiWebhookCreate 
from .antinuke .antiwebhookdl import AntiWebhookDelete 









from .automod .antispam import AntiSpam 
from .automod .anticaps import AntiCaps 
from .automod .antilink import AntiLink 
from .automod .anti_invites import AntiInvite 
from .automod .anti_mass_mention import AntiMassMention 
from .automod .anti_emoji_spam import AntiEmojiSpam 

from .moderation .ban import Ban 
from .moderation .unban import Unban 
from .moderation .timeout import Mute 
from .moderation .unmute import Unmute 
from .moderation .lock import Lock 
from .moderation .unlock import Unlock 
from .moderation .hide import Hide 
from .moderation .unhide import Unhide 
from .moderation .kick import Kick 
from .moderation .warn import Warn 
from .moderation .role import Role 
from .moderation .message import Message 
from .moderation .moderation import Moderation 
from .moderation .topcheck import TopCheck 
from .moderation .snipe import Snipe 


async def setup (bot :Truxx ):

    cogs_to_load =[
    (Help ,"Help"),
    (HelpSlash ,"HelpSlash"),
    (TrackingCog ,"TrackingCog"),
    (Unblacklist ,"Unblacklist"),
    (General ,"General"),
    (Music ,"Music"),
    (Automod ,"Automod"),

    (Welcomer ,"Welcomer"),
    (Logging ,"Logging"),
    (Extra ,"Extra"),
    (Voice ,"Voice"),
    (Owner ,"Owner"),
    (afk ,"afk"),
    (Embed ,"Embed"),
    (Media ,"Media"),
    (Invcrole ,"Invcrole"),
    (Giveaway ,"Giveaway"),
    (Steal ,"Steal"),
    (AdvancedTicketSystem ,"AdvancedTicketSystem"),
    (Timer ,"Timer"),
    (Blacklist ,"Blacklist"),
    (Block ,"Block"),
    (Nightmode ,"Nightmode"),
    (Badges ,"Badges"),
    (Antinuke ,"Antinuke"),
    (Whitelist ,"Whitelist"),
    (Unwhitelist ,"Unwhitelist"),
    (Extraowner ,"Extraowner"),
    (Slots ,"Slots"),
    (Blackjack ,"Blackjack"),
    (Stats ,"Stats"),
    (Emergency ,"Emergency"),
    (Status ,"Status"),
    (NoPrefix ,"NoPrefix"),
    (FilterCog ,"FilterCog"),
    (Global ,"Global"),


    (_general ,"_general"),
    (_voice ,"_voice"),
    (_games ,"_games"),
    (_welcome ,"_welcome"),
    (ticket ,"_ticket"),


    (_antinuke ,"_antinuke"),
    (_automod ,"_automod"),
    (_music ,"_music"),
    (_extra ,"_extra"),

    (_giveaway ,"_giveaway"),
    (_moderation ,"_moderation"),
    (_server ,"_server"),
    (_tracking ,"_tracking"),
    (_logging ,"_logging"),
    (_counting ,"_counting"),
    (_crew ,"_crew"),
    (_ignore ,"_ignore"),
    (AutoBlacklist ,"AutoBlacklist"),
    (Guild ,"Guild"),
    (Errors ,"Errors"),
    (Autorole2 ,"Autorole2"),
    (Autorole ,"Autorole"),
    (greet ,"greet"),
    (AutoResponder ,"AutoResponder"),
    (Mention ,"Mention"),
    (AutoRole ,"AutoRole"),
    (AutoReaction ,"AutoReaction"),
    (AutoReactListener ,"AutoReactListener"),
    (Ship ,"Ship"),
    (NotifCommands ,"NotifCommands"),
    (AntiMemberUpdate ,"AntiMemberUpdate"),
    (AntiBan ,"AntiBan"),
    (AntiBotAdd ,"AntiBotAdd"),
    (AntiChannelCreate ,"AntiChannelCreate"),
    (AntiChannelDelete ,"AntiChannelDelete"),
    (AntiChannelUpdate ,"AntiChannelUpdate"),
    (AntiEveryone ,"AntiEveryone"),
    (AntiGuildUpdate ,"AntiGuildUpdate"),
    (AntiIntegration ,"AntiIntegration"),
    (AntiKick ,"AntiKick"),
    (AntiPrune ,"AntiPrune"),
    (AntiRoleCreate ,"AntiRoleCreate"),
    (AntiRoleDelete ,"AntiRoleDelete"),
    (AntiRoleUpdate ,"AntiRoleUpdate"),
    (AntiWebhookUpdate ,"AntiWebhookUpdate"),
    (AntiWebhookCreate ,"AntiWebhookCreate"),
    (AntiWebhookDelete ,"AntiWebhookDelete"),
    (AntiSpam ,"AntiSpam"),
    (AntiCaps ,"AntiCaps"),
    (AntiLink ,"AntiLink"),
    (AntiInvite ,"AntiInvite"),
    (AntiMassMention ,"AntiMassMention"),
    (AntiEmojiSpam ,"AntiEmojiSpam"),
    (Ban ,"Ban"),
    (Unban ,"Unban"),
    (Mute ,"Mute"),
    (Unmute ,"Unmute"),
    (Lock ,"Lock"),
    (Unlock ,"Unlock"),
    (Hide ,"Hide"),
    (Unhide ,"Unhide"),
    (Kick ,"Kick"),
    (Warn ,"Warn"),
    (Role ,"Role"),
    (Message ,"Message"),
    (Moderation ,"Moderation"),
    (TopCheck ,"TopCheck"),
    (Snipe ,"Snipe"),

    ]

    failed_cogs =[]
    loaded_cogs =0 

    for cog_class ,cog_name in cogs_to_load :
        try :
            await bot .add_cog (cog_class (bot ))
            loaded_cogs +=1 
        except Exception as e :
            failed_cogs .append (cog_name )
            print (f"{Fore.RED}✗ Failed to load cog {cog_name}: {str(e)}{Style.RESET_ALL}")

            if "database"in str (e ).lower ()or "import"in str (e ).lower ():
                traceback .print_exc ()


    if failed_cogs :
        print (f"{Fore.RED}✗ Failed to load {len(failed_cogs)} cogs: {', '.join(failed_cogs)}{Style.RESET_ALL}")
    else :
        print (f"{Fore.GREEN}✓ All {loaded_cogs} cogs loaded successfully{Style.RESET_ALL}")



"""
: ! zvtxr4tnx._ !
    + Discord: zvtxr4tnx._
    + Community: https://dsc.gg/zvtxr4tnx._ (Truxx)
    + for any queries reach out Community or DM me.
"""