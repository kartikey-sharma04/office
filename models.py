from pymongo.mongo_client import MongoClient
from pymongo.server_api import ServerApi

uri = "mongodb+srv://kartik:kartiksharma004@kartikey.9su6vfu.mongodb.net/?appName=kartikey"

client = MongoClient(uri, server_api=ServerApi('1'))
db = client["office"]   # Database name

def create_transcription_schema():
    collection_name = "kartikey"  # Collection name

    # Create collection if it doesn't exist
    if collection_name not in db.list_collection_names():
        db.create_collection(collection_name)
        print("✔ kartikey collection created.")
    else:
        print("✔ kartikey collection already exists.")

    # JSON Schema Validation (optional but GOOD practice)
    schema = {
        "$jsonSchema": {
            "bsonType": "object",
            "required": ["call_id", "transcription"],
            "properties": {
                "call_id": {
                    "bsonType": "string",
                    "description": "Unique ID of the call"
                },
                "transcription": {
                    "bsonType": "array",
                    "items": {
                        "bsonType": "string"
                    },
                    "description": "List of transcription lines"
                }
            }
        }
    }

    # Apply schema validation
    db.command("collMod", collection_name, validator=schema)

    # Create unique index on call_id
    db[collection_name].create_index([("call_id", 1)], unique=True)

    print("✔ Unique index on call_id created!")
    print("✔ Schema validation applied!")


if __name__ == "__main__":
    try:
        client.admin.command("ping")
        print("Connected to MongoDB!")
        create_transcription_schema()
    except Exception as e:
        print("❌ Error:", e)
