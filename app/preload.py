from transformers import pipeline
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def download_model():
    model_name = "openai/whisper-small"
    logger.info(f"Model indiriliyor: {model_name}...")
    
    pipeline(
        "automatic-speech-recognition",
        # model="openai/whisper-large-v3-turbo",
        model="openai/whisper-small",
        return_timestamps=True,
        device="cpu",
    )
    logger.info("Model indirme ve cache işlemi tamamlandı.")

if __name__ == "__main__":
    download_model()