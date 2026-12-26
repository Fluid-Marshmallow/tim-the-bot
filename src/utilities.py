# External Dependencies
import logging
import os
import time


def logging_setup(logging_folder_path, level=logging.INFO):
    log_file_name = f"log_{time.strftime("%Y-%m-%d_%H-%M-%S")}.log"
    log_file_path = os.path.join(logging_folder_path, log_file_name)
    
    logging.basicConfig(
        filename=log_file_path,
        level=level,
        format='%(asctime)s %(levelname)-8s %(name)s: %(message)s',
        datefmt="%Y-%m-%d %H:%M:%S"
        )


async def get_channel(client, channel_id_env_key):
    return await client.fetch_channel(os.getenv(channel_id_env_key))
