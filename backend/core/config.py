from dotenv import load_dotenv
import os

load_dotenv()

MODEL_PATH = os.getenv("MODEL_PATH", "ml/artifacts/fraud_model.pkl")
MODEL_VERSION = os.getenv("MODEL_VERSION", "v0.1")
APP_NAME = os.getenv("APP_NAME", "SardineShield")