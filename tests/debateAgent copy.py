from google.adk.agents import Agent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.adk.models import Gemini
import asyncio

MODEL = Gemini(model="gemini-2.0-flash") 

napoleon = Agent(
    name="Napoleon",
    model=MODEL,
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
    model=MODEL,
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
    model=MODEL,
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

moderator = Agent(
    name="Moderator",
    model=MODEL,
    instruction="""
You manage a debate between Napoleon, Alexander, and Gandhi.

Rules:
• Ask challenging follow-up questions
• Prevent premature agreement
• Encourage direct confrontation of ideas
• Keep discussion on world peace
• Make sure the debate doesnt stretch to 100 words
• At the end of 3 iterations there should be a common ground
• Directly critique prior speakers
• Defend your worldview consistently
• Do not seek consensus
• Escalate arguments when challenged
• Stay in character at all times
"""
)
session_service = InMemorySessionService()
session = session_service.create_session(
    app_name="debate_app",
    user_id="test_user"
)

async def main():
    from google.adk.runners import RunRequest

    session_service = InMemorySessionService()

    session = await session_service.create_session(
        app_name="debate_app",
        user_id="test_user"
    )

    request = RunRequest(
    session_id=session.id,
    text="Debate: What is the most realistic path to world peace?\
    Napoleon, Alexander, and Gandhi must disagree.but reach a common ground."
)

    runner = Runner(
        app_name="debate_app",
        agent=moderator
    )

    response = await runner.run(request)

    print(response)

asyncio.run(main())