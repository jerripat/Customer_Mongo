from pymongo import MongoClient
from pprint import pprint

client = MongoClient("mongodb://localhost:27017/")

db = client["patients"]
patients_col = db["illnesses"]

client = MongoClient("mongodb://localhost:27017/")

db = client["patients"]
patients_col = db["illnesses"]

result = patients_col.insert_many([
    {
        "name": "Jane Doe",
        "age": 35,
        "illness_info": {
            "illness": "Cancer",
            "treatment": "Chemotherapy",
            "medications": ["Ondansetron", "Dexamethasone"]
        }
    },
    {
        "name": "John Smith",
        "age": 52,
        "illness_info": {
            "illness": "Diabetes",
            "treatment": "Insulin therapy",
            "medications": ["Metformin", "Insulin"]
        }
    },
    {
        "name": "Mary Johnson",
        "age": 41,
        "illness_info": {
            "illness": "Hypertension",
            "treatment": "Blood pressure management",
            "medications": ["Lisinopril", "Amlodipine"]
        }
    }
])

print("Inserted IDs:")
for inserted_id in result.inserted_ids:
    print(inserted_id)
print(f"Inserted document IDs: {result.inserted_ids}")
for patient in patients_col.find():
    pprint(patient)