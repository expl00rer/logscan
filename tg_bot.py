import requests

def send_message(token, chat_id, text): 
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    try:
        resp = requests.post(url, json = {"chat_id": chat_id, "text": text}, timeout=15)
    except (requests.RequestException, ValueError):
        return False
    if resp.ok and resp.json().get("ok") is True:
        return True
    else:
        return False