import asyncio
import os
from dotenv import load_dotenv

from livekit.agents import (
    AutoSubscribe,
    JobContext,
    WorkerOptions,
    cli,
)

from livekit.agents.voice import AgentSession, Agent
from livekit.plugins import cartesia, deepgram, openai

load_dotenv()


def prewarm(proc):

    print("Using GROQ")
    print(os.getenv("GROQ_API_KEY")[:10])

    proc.userdata["stt"] = deepgram.STT()

    proc.userdata["tts"] = cartesia.TTS()
    model="sonic-3",
    voice="9626c31c-bec5-4cca-baa8-f8ba9e84c8bc"
    proc.userdata["llm"] = openai.LLM(
        model="llama-3.3-70b-versatile",
        api_key=os.getenv("GROQ_API_KEY"),
        base_url="https://api.groq.com/openai/v1"
    )

async def entrypoint(ctx: JobContext):
    await ctx.connect(
        auto_subscribe=AutoSubscribe.AUDIO_ONLY
    )

    agent = Agent(
        instructions="""
        You are a helpful voice assistant.
        Answer naturally and briefly.
        """
    )

    session = AgentSession(
        stt=ctx.proc.userdata["stt"],
        llm=ctx.proc.userdata["llm"],
        tts=ctx.proc.userdata["tts"],
    )

    await session.start(
        agent=agent,
        room=ctx.room
    )

    await session.say(
        "Hello! How can I help you today?"
    )

    while True:
        await asyncio.sleep(1)


if __name__ == "__main__":
    cli.run_app(
        WorkerOptions(
            entrypoint_fnc=entrypoint,
            prewarm_fnc=prewarm,
            agent_name="kirti-voice-agent"
        )
    )