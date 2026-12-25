from agents import Agent, Runner
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

# Load OPENAI_API_KEY from .env in agent-practice/ or current folder
load_dotenv(Path(__file__).resolve().parent / ".env")
load_dotenv()
# Step 1: Define the agent (name + instructions + model)
agent = Agent(
    name="Quick Helper",
    instructions="Give very brief, one-sentence answers.",
    model="gpt-4.1-mini",  # Faster, cheaper model
)

# Step 2: Run the agent (Runner handles the full loop)
result = Runner.run_sync(agent, "When did humans land on the moon?")

# Step 3: Read the final output
print(result.final_output)