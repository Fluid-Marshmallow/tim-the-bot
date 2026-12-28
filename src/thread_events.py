# External Dependencies
import datetime
import discord
import logging
import os

# Internal Dependencies
from utilities import *

# Logging
logger = logging.getLogger(__name__)


def thread_event_callbacks(client):

    @client.event
    # Called whenever a thread is created
    async def on_thread_create(thread):
        time_string = datetime.datetime.strftime(thread.created_at, "%m-%d-%Y at %H:%M")
        log_message = f"A new thread has been made! It has been named `{thread.name}`, and was born on {time_string}."
        logger.info(log_message)

        try:
            log_channel = await get_channel(client, "THREAD_LOG_CHANNEL_ID")
            await log_channel.send(log_message)
        except:
            logger.error("Message from method 'on_thread_create' failed to send.")

    @client.event
    # Called whenever a thread is joined
    async def on_thread_join(thread):
        log_message = f"The thread '{thread.name}' has been joined, whatever that means."
        logger.info(log_message)

        try:
            log_channel = await get_channel(client, "THREAD_LOG_CHANNEL_ID")
            await log_channel.send(log_message)
        except:
            logger.error("Message from method 'on_thread_join' failed to send.")

    @client.event
    # Called whenever a thread is updated
    async def on_thread_update(before, after):
        if (before.name == after.name):
            return
        
        log_message = f"A thread has moved on to a new part of it's life! `{before.name}` has become `{after.name}`!"
        logger.info(log_message)

        try:
            log_channel = await get_channel(client, "THREAD_LOG_CHANNEL_ID")
            await log_channel.send(log_message)
        except:
            logger.error("Message from method 'on_thread_join' failed to send.")

    @client.event
    # Called whenever a thread is removed
    async def on_thread_remove(thread):
        time_string = datetime.datetime.strftime(thread.created_at, "%m-%d-%Y at %H:%M")
        log_message = f"A thread has been removed. `{thread.name}` was born on {time_string}, and hopefully lived a fruitful life."
        logger.info(log_message)

        try:
            log_channel = await get_channel(client, "THREAD_LOG_CHANNEL_ID")
            await log_channel.send(log_message)
        except:
            logger.error("Message from method 'on_thread_remove' failed to send.")

    @client.event
    # Called whenever a thread is deleted
    async def on_thread_delete(thread):
        time_string = datetime.datetime.strftime(thread.created_at, "%m-%d-%Y at %H:%M")
        log_message = f"A thread has passed away. `{thread.name}` was born on {time_string}, and hopefully lived a fruitful life."
        logger.info(log_message)

        try:
            log_channel = await get_channel(client, "THREAD_LOG_CHANNEL_ID")
            await log_channel.send(log_message)
        except:
            logger.error("Message from method 'on_thread_delete' failed to send.")