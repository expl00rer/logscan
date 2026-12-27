from tg_bot import send_message
import os
import requests
from dotenv import load_dotenv

load_dotenv()
token = os.getenv("TG_BOT_TOKEN")
chat_id = os.getenv("TG_CHAT_ID")

send_message(token, chat_id, "test")
