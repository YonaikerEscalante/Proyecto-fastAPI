#from fastapi import FastAPI
from pymongo.mongo_client import MongoClient
#from pymongo.server_api import ServerApi
import motor.motor_asyncio

app = "__name__"

# Create a new client and connect to the server

client = MongoClient("mongodb+srv://Yonaiker:0139stiw15cd@proyectoiec.es90nbz.mongodb.net/?appName=ProyectoIEC")

db = client["ProyectoIEC"]
collection = db["Libros"]

MONGO_DETAILS = "mongodb+srv://Yonaiker:0139stiw15cd@proyectoiec.es90nbz.mongodb.net/?appName=ProyectoIEC"

client = motor.motor_asyncio.AsyncIOMotorClient(MONGO_DETAILS)
database = client.ProyectoIEC

post_collection = database.get_collection("posts")