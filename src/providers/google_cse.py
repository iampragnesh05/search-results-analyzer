import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GOOGLE_CSE_API_KEY")
CX = os.getenv("GOOGLE_CSE_CX")

class GoogleCSEError(Exception):
    pass

def search_keyword(keyword: str, *, gl="in", hl="en", num=10) -> dict:
    if not API_KEY or not CX:
        raise GoogleCSEError("Missing GOOGLE_CSE_API_KEY or GOOGLE_CSE_CX in .env")

    url = "https://www.googleapis.com/customsearch/v1"
    params = {
        "key": API_KEY,
        "cx": CX,
        "q": keyword,
        "num": num,   # max 10
        "gl": gl,
        "hl": hl
    }

    r = requests.get(url, params=params, timeout=30)
    data = r.json()

    # API errors come in JSON
    if "error" in data:
        msg = data["error"].get("message", "Unknown API error")
        raise GoogleCSEError(msg)

    return data
