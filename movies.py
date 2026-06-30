from pymongo import MongoClient
from pprint import pprint

client = MongoClient("mongodb://localhost:27017/")
db = client["movieData"]
movies_collection = db["movies"]

results = movies_collection.find({
    "$and": [
        {"rating.average": {"$lt": 8.0}},
        {"genres": "Drama"}
    ]
})

for movie in results:
    pprint(movie)