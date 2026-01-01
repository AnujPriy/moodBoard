from fastapi import FastAPI
from dotenv import load_dotenv
import os
from backend.app.routes import routine


load_dotenv()

app = FastAPI(title="Personal Moodboard App")

app.include_router(routine.router)

@app.get("/")
def root():
    return {"message": "Moodboard App backend is running 🚀"}

@app.get("/health")
def health():
    return {
        "openai_key_loaded": bool(os.getenv("OPENAI_API_KEY"))
    }
