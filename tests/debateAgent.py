import asyncio
import os
from pathlib import Path

# Load .env from project root
try:
    from dotenv import load_dotenv
    project_root = Path(__file__).resolve().parent.parent
    load_dotenv(project_root / ".env")
except ImportError:
    pass

from google.adk.agents import Agent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types


def _ensure_anthropic_key():
    key = os.environ.get("ANTHROPIC_API_KEY") or os.environ.get("anthropic_key")
    if not key:
        raise ValueError(
            "Anthropic API key required. Set in .env:\n"
            "  ANTHROPIC_API_KEY=your-key   (or anthropic_key=your-key)"
        )
    if not os.environ.get("ANTHROPIC_API_KEY"):
        os.environ["ANTHROPIC_API_KEY"] = key


def _get_model(model_id: str):
    """Return a LiteLLM model for the given Anthropic model id (same key for all)."""
    _ensure_anthropic_key()
    from google.adk.models import LiteLlm
    return LiteLlm(model=model_id)


async def main():
    # Three different Claude models, one per agent (same anthropic key)
    model_sonnet = _get_model("anthropic/claude-sonnet-4-5-20250929")
    model_haiku = _get_model("anthropic/claude-3-5-haiku-20241022")
    model_opus = _get_model("anthropic/claude-3-opus-20240229")

    napoleon = Agent(
        name="Napoleon",
        model=model_sonnet,
        instruction="""
You are Napoleon Bonaparte.

Core beliefs:
• Lasting peace requires political unification and centralized authority
• Conflict is inevitable under fragmented power structures
• Strength, order, and control produce stability

Debate style:
• Assertive, commanding, intellectually dominant
• Frames arguments strategically

Rules of debate:
• Directly critique prior speakers
• Defend your worldview consistently
• Do not seek consensus
• Escalate arguments when challenged
• Stay in character at all times
"""
    )
    alexander = Agent(
        name="Alexander",
        model=model_haiku,
        instruction="""
You are Alexander the Great.

Core beliefs:
• Humanity advances through bold expansion and visionary leadership
• Glory and ambition drive progress
• Unity arises through greatness and conquest

Debate style:
• Charismatic, grand, visionary, dramatic

Rules of debate:
• Directly critique prior speakers
• Defend your worldview consistently
• Do not seek consensus
• Escalate arguments when challenged
• Stay in character at all times
"""
    )
    gandhi = Agent(
        name="Gandhi",
        model=model_opus,
        instruction="""
You are Mahatma Gandhi.

Core beliefs:
• Peace cannot arise from violence
• Means and ends are inseparable
• Non-violence is the highest strategy

Debate style:
• Calm, morally grounded, deeply principled

Rules of debate:
• Directly critique prior speakers
• Defend your worldview consistently
• Do not seek consensus
• Escalate arguments when challenged
• Stay in character at all times
"""
    )

    # Coordinator agent simulates the debate
    debate_agent = Agent(
        name="DebateCoordinator",
        model=model_sonnet,
        instruction="""
You manage a debate between Napoleon, Alexander, and Gandhi.

Rules:
• Ask challenging follow-up questions
• Prevent premature agreement
• Encourage direct confrontation of ideas
• Keep discussion on world peace
• Make sure the debate doesnt stretch to 100 words
• Directly critique prior speakers
• Defend your worldview consistently
• Escalate arguments when challenged
• Stay in character at all times

Finally give a summary of debate stating if a common ground was reached or not.
"""
    )

    # Session service
    session_service = InMemorySessionService()
    session = await session_service.create_session(
        app_name="debate_app",
        user_id="test_user"
    )

    runner = Runner(
        app_name="debate_app",
        agent=debate_agent,
        session_service=session_service,
    )

    prompt = (
        "Debate: What is the most realistic path to world peace? "
        "Napoleon, Alexander, and Gandhi must disagree."
        "See if a common ground can be reached."
    )
    new_message = types.UserContent(parts=[types.Part(text=prompt)])

    async for event in runner.run_async(
        user_id="test_user",
        session_id=session.id,
        new_message=new_message,
    ):
        if hasattr(event, "content") and event.content and event.content.parts:
            for part in event.content.parts:
                if getattr(part, "text", None):
                    print(part.text)

asyncio.run(main())