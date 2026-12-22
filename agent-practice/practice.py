from langchain.chat_models import init_chat_model
from langchain.agents import create_agent
from langchain.tools import tool


model = init_chat_model("openai:gpt-4o-mini")


@tool
def add(a: float, b: float) -> float:
    """Add two numbers together."""
    return a + b


@tool
def multiply(a: float, b: float) -> float:
    """Multiply two numbers together."""
    return a * b


@tool
def subtract(a: float, b: float) -> float:
    """Subtract b from a."""
    return a - b


@tool
def divide(a: float, b: float) -> float:
    """Divide a by b. The divisor b must not be zero."""
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b


tools = [add, multiply, subtract, divide]

agent = create_agent(
    model=model,
    tools=tools,
    system_prompt=(
        "You are a math assistant. "
        "Use the provided tools for arithmetic calculations."
    ),
)


def run_agent(question: str):
    """Run the agent and print its final response."""
    result = agent.invoke({
        "messages": [
            {"role": "user", "content": question}
        ]
    })

    #print("Agent:", result["messages"][-1].content)
    for message in result["messages"]:
        message.pretty_print()

run_agent(
    "What is 45 plus 15, then divide that result by 15?"
)