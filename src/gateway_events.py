# External Dependencies
import discord
import logging
import os

# Internal Dependencies
from utilities import get_channel

# Logging
logger = logging.getLogger(__name__)


def gateway_event_callbacks(client):

    @client.event
    # Called when the client is done preparing the data received from Discord
    async def on_ready():
        log_message = f"{client.user} is logged in."
        logger.info(log_message)
        print(log_message)

        try:
            log_channel = await get_channel(client, "GENERAL_CHANNEL_ID")
            await log_channel.send(log_message)
        except:
            logger.error("Message from method 'on_ready' failed to send.")
        