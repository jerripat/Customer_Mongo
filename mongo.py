from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")

db = client["customers"]
products_collection = db["products"]

product = {
    "name": "Amazing Product",
    "price": 12.99
}

result = products_collection.insert_one(product)

for x in result:
    print("Inserted ID:", result.inserted_id)