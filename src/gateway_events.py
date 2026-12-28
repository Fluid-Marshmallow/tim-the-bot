# External Dependencies
import discord
import logging
import os

# Internal Dependencies
from utilities import *

# Logging
logger = logging.getLogger(__name__)


def gateway_event_callbacks(client, should_whitelist_all_non_waiting_members = False):

    @client.event
    # Called when the client is done preparing the data received from Discord
    async def on_ready():
        log_message = f"{client.user} is logged in."
        logger.info(log_message)
        print(log_message)

        guild = client.get_guild(int(os.getenv("SERVER_ID")))

        if should_whitelist_all_non_waiting_members and guild is not None:
            whitelist_all_non_waiting_members(guild)