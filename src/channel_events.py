# External Dependencies
import datetime
import discord
import logging
import os

# Internal Dependencies
from utilities import *

# Logging
logger = logging.getLogger(__name__)


def channel_event_callbacks(client):
    discord.TextChannel.created_at
    @client.event
    # Called whenever a guild channel is created
    async def on_guild_channel_create(channel):
        time_string = datetime.datetime.strftime(channel.created_at, "%m-%d-%Y at %H:%M")
        log_message = f"A new channel has been made! It has been named `{channel.name}`, and was born on {time_string}."
        logger.info(log_message)

        try:
            log_channel = await get_channel(client, "CHANNEL_LOG_CHANNEL_ID")
            await log_channel.send(log_message)
        except:
            logger.error("Message from method 'on_guild_channel_create' failed to send.")

    @client.event
    # Called whenever a guild channel is created
    async def on_guild_channel_delete(channel):
        time_string = datetime.datetime.strftime(channel.created_at, "%m-%d-%Y at %H:%M")
        log_message = f"A channel has passed away. {channel.name} was born on {time_string}, and hopefully lived a fruitful life."
        logger.info(log_message)

        try:
            log_channel = await get_channel(client, "CHANNEL_LOG_CHANNEL_ID")
            await log_channel.send(log_message)
        except:
            logger.error("Message from method 'on_guild_channel_delete' failed to send.")
    
        
    @client.event
    # Called whenever a guild channel is updated
    async def on_guild_channel_update(before, after):
        if (before.name == after.name):
            return
        
        log_message = f"A channel has moved on to a new part of it's life! {before.name} has become {after.name}!"
        logger.info(log_message)

        try:
            log_channel = await get_channel(client, "CHANNEL_LOG_CHANNEL_ID")
            await log_channel.send(log_message)
        except:
            logger.error("Message from method 'on_guild_channel_update' failed to send.")

    @client.event
    # Called whenever a private group DM is updated
    async def on_private_channel_update(before, after):
        if (before.name == after.name):
            return
                
        log_message = f"A *private* channel has moved on to a new part of it's life! {before.name} has become {after.name}!"
        logger.info(log_message)

        try:
            log_channel = await get_channel(client, "CHANNEL_LOG_CHANNEL_ID")
            await log_channel.send(log_message)
        except:
            logger.error("Message from method 'on_private_channel_update' failed to send.")