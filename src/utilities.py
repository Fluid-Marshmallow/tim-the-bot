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


def read_whitelist():
    whitelist = {}
    with open(os.getenv("WHITELIST_FILE_PATH")) as whitelist_file:
        whitelist_file.readline()
        for line in whitelist_file.readlines():
            id, name = line.strip().split(',')
            whitelist[int(id)] = name
    return whitelist


def whitelist_all_non_waiting_members(guild):
    whitelist = read_whitelist()
    print("aaaa")
    waiting_role = guild.get_role(int(os.getenv("WAITING_ROLE_ID")))
    print(waiting_role)

    if waiting_role is None:
        return
    
    with open(os.getenv("WHITELIST_FILE_PATH"), 'a') as whitelist_file:
        for member in guild.members:
            if (member.id not in whitelist) and (waiting_role not in member.roles):
                whitelist.append((member.id, member.name))
                            
                line = f"{member.id},{member.name}\n"
                whitelist_file.write(line)


async def get_channel(client, channel_id_env_key):
    return await client.fetch_channel(os.getenv(channel_id_env_key))
