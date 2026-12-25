from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

# Load OPENAI_API_KEY from .env in agent-practice/ or current folder
load_dotenv(Path(__file__).resolve().parent / ".env")
load_dotenv()

client = OpenAI()  # Reads OPENAI_API_KEY from env automatically

response = client.responses.create(
    model="gpt-4.1",
    input="Explain what an AI agent is in one paragraph.",  # Plain string!
)

print(response.output_text)  # Direct shortcut to text