from transformers import pipeline
import os
import logging

logging.basicConfig(level=logging.INFO)


asr_pipeline = pipeline(
    "automatic-speech-recognition",
    # model="openai/whisper-large-v3-turbo",
    model="openai/whisper-small",
    return_timestamps=True,
    device="cpu",
)

def transcribe_audio(audio_path: str):
    result = asr_pipeline(audio_path)

    segments = []
    for chunk in result.get("chunks", []):
        segments.append({
            "start": chunk["timestamp"][0],
            "end": chunk["timestamp"][1],
            "text": chunk["text"]
        })

    if os.path.exists(audio_path):
        os.remove(audio_path)

    return {
        "full_text": result["text"],
        "segments": segments
    }

