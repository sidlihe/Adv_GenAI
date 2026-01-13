import argparse
from config.settings import Settings
from src.ingestion.loader import DataIngester
from src.rag.chain import MultimodalRAG
from src.utils.logger import setup_logger

logger = setup_logger("Main")

def main():
    parser = argparse.ArgumentParser(description="Multimodal RAG with Groq and AstraDB")
    parser.add_argument("--ingest", action="store_true", help="Run data ingestion pipeline")
    parser.add_argument("--query", type=str, help="The question to ask the AI")
    
    args = parser.parse_args()

    # Validate Environment
    try:
        Settings.validate()
    except ValueError:
        logger.critical("System check failed. Exiting.")
        return

    # Handle Ingestion
    if args.ingest:
        logger.info("Initializing ingestion pipeline...")
        ingester = DataIngester()
        ingester.ingest_sample_data()
        logger.info("Ingestion complete.")

    # Handle Query
    if args.query:
        logger.info(f"Initializing RAG pipeline for query: {args.query}")
        rag = MultimodalRAG()
        result = rag.process_query(args.query)
        
        print("\n" + "="*30)
        print("AI RESPONSE")
        print("="*30)
        print(result)
        print("="*30 + "\n")

    if not args.ingest and not args.query:
        parser.print_help()

if __name__ == "__main__":
    main()