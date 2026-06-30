from pymongo import MongoClient
from pprint import pprint

client = MongoClient("mongodb://localhost:27017/")

db = client["customers"]
customers_collection = db["customers"]

customer = customers_collection.find_one({"name": "Albert Twostone"})

if customer:
    pprint(customer.get("hobbies", "No hobbies field found."))
else:
    print("Customer not found.")


print("\nCustomers with sports as a hobby:")

results = customers_collection.find()

for customer in results:
    pprint(customer)