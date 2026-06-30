from pymongo import MongoClient
from pprint import pprint

client = MongoClient("mongodb://localhost:27017/")
db = client["companyData"]
companies_collection = db["company"]

db.company.insert_many([
    {"name": "Tech Innovators", "industry": "Technology", "location": "San Francisco", "employees": 150},
    {"name": "Green Solutions", "industry": "Environmental", "location": "Seattle", "employees": 80},
    {"name": "Health Plus", "industry": "Healthcare", "location": "New York", "employees": 200},
    {"name": "EduTech", "industry": "Education", "location": "Boston", "employees": 120},
    {"name": "FinTech Global", "industry": "Finance", "location": "Chicago", "employees": 300}
])
db.salesStaff.insert_many([
    {"name": "Alice Johnson", "position": "Sales Manager", "region": "West Coast"},
    {"name": "Bob Smith", "position": "Sales Associate", "region": "East Coast"},
    {"name": "Charlie Brown", "position": "Sales Director", "region": "Midwest"},
    {"name": "Diana Prince", "position": "Sales Executive", "region": "South"},
    {"name": "Ethan Hunt", "position": "Sales Representative", "region": "North"}
])

# for company in companies_collection.find():
#     pprint(company)

# for staff in db.salesStaff.find():
#     pprint(staff)

from pymongo import MongoClient
from pprint import pprint

client = MongoClient("mongodb://localhost:27017/")

db = client["customers"]
hobbies_col = db["hobbies"]

# result = hobbies_col.insert_many([
#     {"_id": "sports", "name": "Alice Johnson", "hobbies": ["Hiking", "Photography"]},
#     {"_id": "cooking", "name": "Bob Smith", "hobbies": ["Cooking", "Traveling"]},
#     {"_id": "reading", "name": "Charlie Brown", "hobbies": ["Reading", "Gaming"]},
#     {"_id": "yoga", "name": "Diana Prince", "hobbies": ["Yoga", "Painting"]},
#     {"_id": "running", "name": "Ethan Hunt", "hobbies": ["Running", "Cycling"]}
# ])
#
# print("Inserted IDs:")
# for inserted_id in result.inserted_ids:
#     print(inserted_id)
#
# print("\nAll hobbies documents:")
# for hobby in hobbies_col.find():
#     pprint(hobby)

print("\nHobby document with _id 'sports':")
pprint(hobbies_col.find_one({"_id": "sports"}))