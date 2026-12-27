from tg_bot import send_message
import os
import requests
from dotenv import load_dotenv

load_dotenv()
token = os.getenv("TG_BOT_TOKEN")
chat_id = os.getenv("CHAT_ID")

stat = send_message(token, chat_id, "test")
if stat:
    print(1)
if not stat:
    print(2)