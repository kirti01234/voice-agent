from fastapi import FastAPI, UploadFile
import os

from agent import process_audio

app = FastAPI()

os.makedirs("uploads", exist_ok=True)


@app.post("/voice")
async def voice_chat(
    session_id: str,
    audio: UploadFile
):

    file_path = f"uploads/{audio.filename}"

    with open(file_path, "wb") as f:
        f.write(await audio.read())

    result = process_audio(file_path)

    return {
        "status": "success",
        "session_id": session_id,
        "response": result
    }