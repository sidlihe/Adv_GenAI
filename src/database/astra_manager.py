#Handles connection to AstraDB and embedding generation.
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_astradb import AstraDBVectorStore
import os,sys
from pathlib import Path

from config.settings import Settings
try:
    from src.utils.logger import setup_logger
except ImportError:
    sys.path.append(str(Path(__file__).resolve().parent.parent))
    from src.utils.logger import setup_logger

logger = setup_logger("AstraManager")

class AstraConnector:
    def __init__(self):
        self.embeddings = HuggingFaceEmbeddings(model_name=Settings.EMBEDDING_MODEL)
        self.vector_store = None
        self._connect()

    def _connect(self):
        try:
            # UPDATED: Removed 'autocreate_collection=True' as it is deprecated/removed in newer versions
            self.vector_store = AstraDBVectorStore(
                embedding=self.embeddings,
                collection_name="multimodal_rag_store",
                api_endpoint=Settings.ASTRA_DB_ENDPOINT,
                token=Settings.ASTRA_DB_TOKEN,
            )
            logger.info("Connected to AstraDB Vector Store successfully.")
        except Exception as e:
            logger.error(f"Failed to connect to AstraDB: {e}")
            raise

    def get_vector_store(self):
        return self.vector_store

    def clear_database(self):
        """Use with caution: Clears the collection"""
        try:
            self.vector_store.delete_collection()
            logger.info("Database collection cleared.")
        except Exception as e:
            logger.warning(f"Could not clear collection (might not exist): {e}")

if __name__ == "__main__":
    # Test the connection independently
    try:
        Settings.validate()
        connector = AstraConnector()
        store = connector.get_vector_store()
        logger.info("Connection test passed.")
    except Exception as e:
        logger.error(f"Connection test failed: {e}")