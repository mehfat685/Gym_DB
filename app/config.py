import json
from pathlib import Path

import mysql.connector


def connect():
    config_path = Path(__file__).with_name("config.json")

    with open(config_path,"r",encoding="utf-8") as file:
        config = json.load(file)


    return mysql.connector.connect(
        host=config["host"],
        port=config["port"],
        user=config["user"],
        password=config["password"],
        database="GymDB",
        autocommit=False,
        connection_timeout=5,
        use_pure=True


    )