#Loads and validates environment variables.
import os
from dotenv import load_dotenv
import sys
from pathlib import Path

try:
    from src.utils.logger import setup_logger
except ImportError:
    sys.path.append(str(Path(__file__).resolve().parent.parent))
    from src.utils.logger import setup_logger

logger = setup_logger("Config")

load_dotenv()

class Settings:
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")
    ASTRA_DB_ENDPOINT = os.getenv("ASTRA_DB_API_ENDPOINT")
    ASTRA_DB_TOKEN = os.getenv("ASTRA_DB_APPLICATION_TOKEN")
    
    # Model Configuration
    # Using Llama-3.2-11b-vision-preview for multimodal capabilities
    MODEL_NAME = "llama-3.3-70b-versatile" 
    EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

    @classmethod
    def validate(cls):
        if not cls.GROQ_API_KEY:
            logger.error("Missing GROQ_API_KEY in .env")
            raise ValueError("GROQ_API_KEY is missing")
        if not cls.ASTRA_DB_ENDPOINT or not cls.ASTRA_DB_TOKEN:
            logger.error("Missing AstraDB credentials in .env")
            raise ValueError("AstraDB credentials are missing")
        logger.info("Configuration validated successfully.")

if __name__ == "__main__":
    Settings.validate()