#retrieves the document, extracts the image URL, and sends both the user 
# question and the image URL to Groq.
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage
import os,sys
from pathlib import Path
try:
    from src.database.astra_manager import AstraConnector
    from src.utils.logger import setup_logger
except ImportError:
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    from src.database.astra_manager import AstraConnector

from config.settings import Settings

logger = setup_logger("RAGChain")

class MultimodalRAG:
    def __init__(self):
        self.connector = AstraConnector()
        self.vector_store = self.connector.get_vector_store()
        
        # Initialize Groq
        self.llm = ChatGroq(
            temperature=0,
            model_name=Settings.MODEL_NAME,
            groq_api_key=Settings.GROQ_API_KEY
        )

    def process_query(self, user_query: str):
        logger.info(f"Processing query: {user_query}")
        
        # 1. Retrieval
        retriever = self.vector_store.as_retriever(search_kwargs={"k": 1})
        docs = retriever.invoke(user_query)
        
        if not docs:
            logger.warning("No relevant documents found.")
            return "I could not find any relevant information in the database."

        doc = docs[0]
        image_url = doc.metadata.get("image_url")
        text_context = doc.page_content
        
        logger.info(f"Retrieved context: {text_context[:50]}...")
        logger.info(f"Retrieved Image URL: {image_url}")

        # 2. Generation (Text-Only Fallback Mode)
        # Since we are forced to use llama-3.3 (Text Only), we format the prompt differently.
        
        prompt_content = (
            f"You are a helpful assistant. \n"
            f"Context Information: {text_context}\n"
            f"Reference Image URL: {image_url}\n\n"
            f"User Question: {user_query}\n\n"
            f"Answer the question based on the text context provided."
        )

        messages = [
            HumanMessage(content=prompt_content)
        ]

        try:
            logger.info(f"Sending request to Groq ({Settings.MODEL_NAME})...")
            response = self.llm.invoke(messages)
            return response.content
        except Exception as e:
            logger.error(f"Error during LLM generation: {e}")
            return "An error occurred while processing the request."

if __name__ == "__main__":
    Settings.validate()
    rag = MultimodalRAG()
    answer = rag.process_query("What does the chart say about Q3 performance?")
    print("\n--- Final Answer ---\n")
    print(answer)
