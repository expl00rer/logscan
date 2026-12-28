import os
import json
from dotenv import load_dotenv

def load_env():
    load_dotenv()
    token = os.getenv("TG_BOT_TOKEN")
    chat_id = os.getenv("TG_CHAT_ID")
    if not token or not chat_id:
        raise ValueError("TG_BOT_TOKEN or TG_CHAT_ID not set in .env")
    return token, chat_id

def load_config(path="config.json"):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)