# External Dependencies
import discord
import logging
import os

from dotenv import load_dotenv

# Internal Dependencies
from channel_events import *
from gateway_events import *
from member_events import *
from message_events import *
from thread_events import *
from utilities import *

# Logging
logger = logging.getLogger(__name__)

# Constants
LOGGING_FOLDER_PATH = "logs"


def main():

    # Set up logging
    load_dotenv()
    logging_setup(LOGGING_FOLDER_PATH)
    logger.info("Log has been created.")

    # Set up Discord client
    intents = discord.Intents.all()
    client = discord.Client(intents=intents)
            
    # channel_event_callbacks(client)
    # logger.info("Channel events are ready.")

    gateway_event_callbacks(client, False)
    logger.info("Gateway events are ready.")

    member_event_callbacks(client)
    logger.info("Member events are ready.")
    
    # message_event_callbacks(client)
    # logger.info("Message events are ready.")

    # thread_event_callbacks(client)
    # logger.info("Thread events are ready.")

    client.run(os.getenv("TIM_THE_BOT_TOKEN"))

    
if __name__ == "__main__":
    main()