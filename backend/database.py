# from pymongo import MongoClient

# MONGO_URL = "mongodb+srv://admin:<nehushh@28>@cluster0.xxxxx.mongodb.net/?retryWrites=true&w=majority"

# client = MongoClient(MONGO_URL)

# db = client["student_db"]
# students_collection = db["students_mang"]

from pymongo import MongoClient
from urllib.parse import quote_plus

username = "neha_db_user"
password = quote_plus("nehushhh28")

MONGO_URL = f"mongodb+srv://{username}:{password}@student.zlnpmuj.mongodb.net/student_db?retryWrites=true&w=majority&appName=student"

client = MongoClient(MONGO_URL)

db = client["student_db"]
students_collection = db["students_mang"]