"""Project configuration values and environment settings."""

import os
from pathlib import Path

from dotenv import load_dotenv

NEWS_API_KEY = "21795099f7e84a92acfa40ff0ce9433e"
FACT_CHECK_API_KEY = "AIzaSyDnm9NMeTXME14wJxVnESwP88hysOfRSIE" 

BASE_DIR = Path(__file__).resolve().parent
ENV_PATH = BASE_DIR / ".env"

load_dotenv(dotenv_path=ENV_PATH)

NEWS_API_KEY = os.getenv("NEWS_API_KEY")

if not NEWS_API_KEY:
    raise ValueError("Missing NEWS_API_KEY in .env file.")
