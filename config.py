import os
from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")
DB_NAME = os.getenv("DB_NAME", "hospital_db")
EXCEL_PATH = os.getenv("EXCEL_PATH")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
EXCEL_ABS_PATH = os.path.join(BASE_DIR, EXCEL_PATH)

if not MONGO_URI:
    raise Exception("MONGO_URI not found in .env")

client = MongoClient(MONGO_URI)
db = client[DB_NAME]

