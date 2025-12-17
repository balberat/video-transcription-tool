from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.responses import FileResponse

from app.utils import download_youtube_audio
from app.transcription import transcribe_audio

app = FastAPI(title="YouTube Speech-to-Text API")


class TranscribeRequest(BaseModel):
    youtube_url: str

@app.post("/transcribe")
def transcribe(req: TranscribeRequest):
    try:
        audio_path = download_youtube_audio(req.youtube_url)
        result = transcribe_audio(audio_path)
        return result

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/")
def serve_frontend():
    return FileResponse("./frontend/index.html")