from astrapy import DataAPIClient
from dotenv import load_dotenv
import os

load_dotenv()

# Initialize the client
client = DataAPIClient()

db = client.get_database(
    os.getenv("ASTRA_DB_API_ENDPOINT"),
    token=os.getenv("ASTRA_DB_APPLICATION_TOKEN"),
)

print(f"Connected to Astra DB. Collections: {db.list_collection_names()}")
