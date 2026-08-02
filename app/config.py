import os

from dotenv import load_dotenv

load_dotenv()

MODEL_PATH = os.getenv("MODEL_PATH")

DEVICE = os.getenv("DEVICE")

API_TITLE = os.getenv("API_TITLE")

API_VERSION = os.getenv("API_VERSION")
API_DESC = os.getenv("API_DESC")