# server.py (inside transcriber-backend)

from fastapi import FastAPI
from record_and_transcribe import record_audio as run_transcription
import uvicorn

app = FastAPI()

@app.get("/")
def home():
    return {"status": "Transcriber backend is active"}

@app.get("/transcribe")
def transcribe_audio():
    result = run_transcription(duration=30)  # duration can be adjusted
    return {"result": result}

if __name__ == "__main__":
    uvicorn.run("server:app", host="127.0.0.1", port=8000, reload=True)
