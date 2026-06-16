from services.stt import speech_to_text
from services.llm import ask_gemini
from services.tts import text_to_speech

from db import transcripts


def process_audio(audio_file):

    # STT
    user_text = speech_to_text(audio_file)

    print("User:", user_text)

    # Gemini
    ai_response = ask_gemini(user_text)

    print("Bot:", ai_response)

    # Save MongoDB
    transcripts.insert_one({
        "user": user_text,
        "assistant": ai_response
    })

    # TTS
    voice_file = text_to_speech(ai_response)

    return voice_file
if __name__ == "__main__":
    print("Voice Agent Started")