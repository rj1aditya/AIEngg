from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

# Load OPENAI_API_KEY from .env in agent-practice/ or current folder
load_dotenv(Path(__file__).resolve().parent / ".env")
load_dotenv()

client = OpenAI()  # Reads OPENAI_API_KEY from env automatically
# Example 1: Current events → model triggers web search
response = client.responses.create(
    model="gpt-4.1",
    tools=[{"type": "web_search"}],  # One line to enable!
    input="What are the latest developments in AI this week?",
)
print(response.output_text)
# Example 2: Known fact → model answers directly (skips search)
response2 = client.responses.create(
    model="gpt-4.1",
    tools=[{"type": "web_search"}],
    input="What is the capital of France?",
)
print(response2.output_text)
