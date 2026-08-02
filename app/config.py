import os

from dotenv import load_dotenv

load_dotenv()

MODEL_PATH = os.getenv("MODEL_PATH")



API_TITLE = os.getenv("API_TITLE")


MODEL_PATH = "models/efficientnet_b0.pth"
API_TITLE="Skin Disease Detection API"
API_DESC="API for Skin Disease Classification using EfficientNet-B0"
