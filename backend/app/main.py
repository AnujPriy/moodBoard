from fastapi import FastAPI

app = FastAPI(title="Personal Moodboard App")

@app.get("/")
def read_root():
    return {"message": "Moodboard App backend is running 🚀"}
