# Real-Time Voice Agent

A production-ready real-time bidirectional voice agent powered by:
- **LiveKit**: WebRTC for real-time audio streaming and session management
- **Deepgram**: Speech-to-Text (STT) with real-time transcription and VAD
- **Grok (xAI)**: LLM brain for natural language understanding and response generation
- **Cartesia**: Text-to-Speech (TTS) for high-quality natural audio
- **LiveKit SIP**: Telephony integration for inbound/outbound calls

## Features
- Human-like conversational flow
- Smart interruption (barge-in) support
- Robust Voice Activity Detection (VAD)
- Real-time bidirectional audio streaming

## Setup Instructions

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure API Keys
Create or update `.env` file with your API keys (use `.env.example` as a template):

```env
LIVEKIT_URL=wss://your-project.livekit.cloud
LIVEKIT_API_KEY=your_livekit_api_key
LIVEKIT_SECRET=your_livekit_secret

DEEPGRAM_API_KEY=your_deepgram_api_key
CARTESIA_API_KEY=your_cartesia_api_key
GROK_API_KEY=your_grok_api_key

MONGO_URL=mongodb://localhost:27017
```

### 3. Run the Voice Agent
```bash
python voice_agent.py dev
```

### 4. Create a Room and Connect
Use the LiveKit CLI, SDK, or Dashboard to create a room and connect the agent.

## Telephony Integration (SIP)

To set up telephony integration:
1. Enable SIP in your LiveKit project
2. Configure SIP trunk (LiveKit SIP or Twilio)
3. Map incoming calls to your agent's room
4. For outbound calls, use LiveKit's SIP API

## Architecture
- **VoicePipelineAgent**: Manages the full audio pipeline
- **Deepgram VAD**: Detects voice activity
- **Deepgram STT**: Transcribes user speech in real-time
- **Grok LLM**: Generates empathetic responses
- **Cartesia TTS**: Converts text to natural speech
