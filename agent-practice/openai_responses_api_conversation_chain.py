from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

# Load OPENAI_API_KEY from .env in agent-practice/ or current folder
load_dotenv(Path(__file__).resolve().parent / ".env")
load_dotenv()

client = OpenAI()  # Reads OPENAI_API_KEY from env automatically

resp1 = client.responses.create(
    model="gpt-4.1",
    input="Hi! My name is Aditya. I'm an engineer who loves hiking.",
)

resp2 = client.responses.create(
    model="gpt-4.1",
    input="What is my name and what do I do for work?",
    previous_response_id=resp1.id,  # Chains the conversation server-side
)

print(resp2.output_text)
# Your name is Alice and you are an engineer who loves hiking.