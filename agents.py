from crewai import Agent
from tools import yt_tool
from dotenv import load_dotenv
import os

load_dotenv()

os.environ["OPENAI_API_KEY"]    = os.getenv("OPENAI_API_KEY")

# Fix 1: gpt-4-0125-preview → gpt-4o (gpt-4-0125-preview is deprecated)
os.environ["OPENAI_MODEL_NAME"] = "gpt-4o"

# ── Blog Researcher Agent ─────────────────────────────────────────────────────
blog_researcher = Agent(
    role='Blog Researcher from Youtube Videos',
    goal='Get the relevant video transcription for the topic {topic} from the provided YT channel',
    verbose=True,        # Fix 2: verboe=True typo → verbose=True
    memory=True,
    backstory=(
        "Expert in understanding videos in AI, Data Science, "
        "Machine Learning and Gen AI and providing suggestions."
    ),
    tools=[yt_tool],
    allow_delegation=True
)

# ── Blog Writer Agent ─────────────────────────────────────────────────────────
blog_writer = Agent(
    role='Blog Writer',
    goal='Narrate compelling tech stories about the video {topic} from YT video',
    verbose=True,
    memory=True,
    backstory=(
        "With a flair for simplifying complex topics, you craft "
        "engaging narratives that captivate and educate, bringing new "
        "discoveries to light in an accessible manner."
    ),
    tools=[yt_tool],
    allow_delegation=False
)