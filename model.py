from database import transcripts

def save_chat(session_id, user_text, bot_text):
    
    data = {
        "session_id": session_id,
        "user": user_text,
        "assistant": bot_text
    }

    result = transcripts.insert_one(data)

    return str(result.inserted_id)