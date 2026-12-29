# External Dependencies
import datetime
import discord
import logging
import os

# Internal Dependencies
from utilities import *

# Logging
logger = logging.getLogger(__name__)


def member_event_callbacks(client):

    @client.event
    # Called when a Member joins a Guild
    async def on_member_join(member):
        member_age = (datetime.datetime.today() - member.created_at).total_seconds()
        whitelist = read_whitelist()
        if (member.id not in whitelist) and (member_age < 604800):
            guild = client.get_guild(int(os.getenv("SERVER_ID")))
            
            if guild is not None:
                waiting_role = guild.get_role(int(os.getenv("WAITING_ROLE_ID")))
                await member.add_roles(waiting_role)

        if (member.nick is not None):
            log_message = f"Wow! {member.nick} (@{member.name}) has joined the server! We now have {len(client.users)} members."
        else:
            log_message = f"Wow! @{member.name} has joined the server! We now have {len(client.users)} members."
        logger.info(log_message)

        try:
            log_channel = await get_channel(client, "MEMBER_LOG_CHANNEL_ID")
            await log_channel.send(log_message)
        except:
            logger.error("Message from method 'on_member_join' failed to send.")
    return
    @client.event
    # Called when a Member leaves a Guild
    async def on_member_remove(member):
        if (member.nick is not None):
            log_message = f"{member.nick} (@{member.name}) has left the server. They were probably lame anyways. We now have {len(client.users)-1} members."
        else:
            log_message = f"{member.name} has left the server. They were probably lame anyways. We now have {len(client.users)-1} members."
        logger.info(log_message)

        try:
            log_channel = await get_channel(client, "MEMBER_LOG_CHANNEL_ID")
            await log_channel.send(log_message)
        except:
            logger.error("Message from method 'on_member_remove' failed to send.")

    @client.event
    # Called when a Member updates their profile        
    async def on_member_update(before, after):
        log_message = ""

        if (before.nick != after.nick):
            log_message += f"{before.name} has changed their nickname from {before.nick} to {after.nick}.\n"
        if (before.roles != after.roles):
            removed_roles = []
            added_roles = []

            for role in before.roles:
                if role not in after.roles:
                    removed_roles.append(role)
            for role in after.roles:
                if role not in before.roles:
                    added_roles.append(role)
            if len(removed_roles) > 0:
                log_message += f"{after.nick} ({after.name}) has lost the following roles: {removed_roles}.\n"
            if len(added_roles) > 0:
                log_message += f"{after.nick} ({after.name}) has gained the following roles: {added_roles}.\n"

        logger.info(log_message)
        
        if len(log_message) > 0:
            try:
                log_channel = await get_channel(client, "MEMBER_LOG_CHANNEL_ID")
                await log_channel.send(log_message)
            except:
                logger.error("Message from method 'on_member_update' failed to send.")

    @client.event
    # Called when a User gets banned from a Guild
    async def on_member_ban(guild, user):
        log_message = f"@{user.name} has been banned from the server. Good riddance. We now have {len(client.users)-1} members."
        logger.info(log_message)
    
        try:
            log_channel = await get_channel(client, "MEMBER_LOG_CHANNEL_ID")
            await log_channel.send(log_message)
        except:
            logger.error("Message from method 'on_member_ban' failed to send.")

    @client.event
    # Called when a User gets unbanned from a Guild
    async def on_member_unban(guild, user):
        log_message = f"{user.name} has been unbanned from the server. Are you sure this is wise? We now have {len(client.users)} members."
        logger.info(log_message)
    
        try:
            log_channel = await get_channel(client, "MEMBER_LOG_CHANNEL_ID")
            await log_channel.send(log_message)
        except:
            logger.error("Message from method 'on_member_unban' failed to send.")