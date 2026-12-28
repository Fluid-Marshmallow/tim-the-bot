# External Dependencies
import discord
import logging
import os

# Internal Dependencies
from utilities import *

# Logging
logger = logging.getLogger(__name__)


def message_event_callbacks(client):

    @client.event
    # Called when a Message is created and sent
    async def on_message(message):
        # FIXME: Give functionality such as checking for slurs, etc
        return
        if message.author == client.user:
            return

    @client.event
    # Called when a Message receives an update event
    async def on_message_edit(before, after):
        if (before.content == after.content):
            return
        
        if (before.author.nick is not None):
            log_message = f"{before.author.nick} ({before.author.name}) regretted something and edited their message.\nBefore: {before.content}\nAfter: {after.content}"
        else:
            log_message = f"{before.author.name} regretted something and edited their message.\nBefore: {before.content}\nAfter: {after.content}"
        logger.info(log_message)

        try:
            log_channel = await get_channel(client, "MESSAGE_LOG_CHANNEL_ID")
            await log_channel.send(log_message)
        except:
            logger.error("Message from method 'on_message_edit' failed to send.")

    @client.event
    # Called when a Message is deleted
    async def on_message_delete(message):

        if type(message.author) is discord.Member:
            if (message.author.nick is not None):
                log_message = f"{message.author.nick} (@{message.author.name}) regretted something and deleted this message: {message.content}"
            else:
                log_message = f"@{message.author.name} regretted something and deleted this message: {message.content}"
        else:
            log_message = f"@{message.author.name} regretted something and deleted this message: {message.content}"
        logger.info(log_message)

        try:
            log_channel = await get_channel(client, "MESSAGE_LOG_CHANNEL_ID")
            await log_channel.send(log_message)
        except:
            logger.error("Message from method 'on_message_delete' failed to send.")

