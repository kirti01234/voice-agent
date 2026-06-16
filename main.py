from fastapi import FastAPI
from agent import process_audio
from dotenv import load_dotenv

load_dotenv()
app = FastAPI()


@app.get("/")
def home():

    return {
        "message": "Voice Agent Running"
    }


@app.post("/voice")

def voice():

    result = process_audio("sample.wav")

    return {
        "audio": result
    }