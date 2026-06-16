from deepgram import DeepgramClient
import os
from dotenv import load_dotenv

load_dotenv()

deepgram = DeepgramClient(
    api_key=os.getenv("DEEPGRAM_API_KEY")
)

def speech_to_text(audio_file):

    with open(audio_file, "rb") as file:

        payload = {"buffer": file}

        result = deepgram.listen.prerecorded.v("1").transcribe_file(
            payload,
            {"model": "nova-2"}
        )

    return result["results"]["channels"][0]["alternatives"][0]["transcript"]
