#This file simulates loading multimodal data. In a real scenario, you would parse PDFs or images. 
# Here, we store a Text Description (for vector search) and an Image URL (for Groq to see).
from langchain_core.documents import Document
import os
from pathlib import Path
import sys

try:
    from src.database.astra_manager import AstraConnector
    from src.utils.logger import setup_logger
except ImportError:
    PROJECT_ROOT = Path(__file__).resolve().parents[2]
    sys.path.insert(0, str(PROJECT_ROOT))

    from src.database.astra_manager import AstraConnector
    from src.utils.logger import setup_logger

from config.settings import Settings

logger = setup_logger("Ingestion")

class DataIngester:
    def __init__(self):
        self.connector = AstraConnector()
        self.vector_store = self.connector.get_vector_store()

    def ingest_sample_data(self):
        """
        Ingests sample multimodal documents.
        We store the description in page_content for semantic search.
        We store the image_url in metadata for the Vision Model to access.
        """
        logger.info("Starting data ingestion...")

        # Example: Two images with descriptions
        documents = [
            Document(
                page_content="A chart showing quarterly revenue growth for 2024. Q1 was 10k, Q2 was 15k, Q3 peaked at 50k.",
                metadata={
                    "source": "financial_report_2024", 
                    "type": "chart", 
                    # Using a placeholder image URL for testing. 
                    # In production, this is an S3 link or a Base64 string.
                    "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/5/52/Chart_Example.png/640px-Chart_Example.png"
                }
            ),
            Document(
                page_content="Technical diagram of a water pump mechanism showing the intake valve and outflow pipe.",
                metadata={
                    "source": "manual_v2", 
                    "type": "diagram",
                    "image_url": "https://upload.wikimedia.org/wikipedia/commons/a/a2/Centrifugal_pump_diagram.png"
                }
            )
        ]

        try:
            ids = self.vector_store.add_documents(documents)
            logger.info(f"Successfully ingested {len(ids)} documents into AstraDB.")
        except Exception as e:
            logger.error(f"Ingestion failed: {e}")

if __name__ == "__main__":
    Settings.validate()
    ingester = DataIngester()
    ingester.ingest_sample_data()