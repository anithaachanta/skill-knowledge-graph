import os
from neo4j import GraphDatabase
from dotenv import load_dotenv

load_dotenv()

URI = os.getenv("COGNODB_URI")
USER = os.getenv("COGNODB_USERNAME", "cognodb")
PASSWORD = os.getenv("COGNODB_PASSWORD")

def get_driver():
    if not URI or not PASSWORD:
        raise ValueError("COGNODB_URI and COGNODB_PASSWORD must be configured in environment variables")
    return GraphDatabase.driver(URI, auth=(USER, PASSWORD))