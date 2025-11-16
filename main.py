from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

from pymongo.mongo_client import MongoClient
from pymongo.server_api import ServerApi
from pymongo.errors import DuplicateKeyError

# -----------------------------
# MongoDB Connection
# -----------------------------
uri = "mongodb+srv://kartik:kartiksharma004@kartikey.9su6vfu.mongodb.net/?appName=kartikey"
client = MongoClient(uri, server_api=ServerApi("1"))
db = client["office"]
collection = db["kartikey"]

# -----------------------------
# Pydantic Model
# -----------------------------
class TranscriptionModel(BaseModel):
    call_id: str
    transcription: List[str]


# -----------------------------
# FastAPI App
# -----------------------------
app = FastAPI()


@app.post("/save-transcription")
async def save_transcription(data: TranscriptionModel):
    """Save transcription lines for a call_id."""
    try:
        doc = {
            "call_id": data.call_id,
            "transcription": data.transcription
        }

        result = collection.insert_one(doc)

        return {
            "status": "success",
            "inserted_id": str(result.inserted_id)
        }

    except DuplicateKeyError:
        raise HTTPException(
            status_code=400,
            detail="call_id already exists — it must be unique."
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


@app.get("/get-transcription/{call_id}")
async def get_transcription(call_id: str):
    """Fetch transcription by call_id."""
    data = collection.find_one({"call_id": call_id}, {"_id": 0})

    if not data:
        raise HTTPException(status_code=404, detail="call_id not found")

    return data


@app.get("/")
def home():
    return {"message": "MongoDB Transcription API Running!"}
