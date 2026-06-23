from enum import Enum
from pathlib import Path

from pydantic import BaseModel
from ollama import chat, Message

# ----------------------------------------------------------------------------
# Define global variables
# ----------------------------------------------------------------------------
PLAN_MODEL = "qwen2.5-coder:3b"
PLAN_PROMPT = Path("./prompts/plan.md").read_text(encoding='utf-8')
PLAN_OPTIONS = {
    "temperature": 0.4,
    "num_ctx": float(8192)
}

#-----------------------------------------------------------------------------
# Define the needed Pydantic classes
#-----------------------------------------------------------------------------
class AgentEnum(str, Enum):
    sysadmin = 'sysadmin'
    developer = 'developer'

class Task(BaseModel):
    name: str
    summary: str
    agent: AgentEnum

class Plan(BaseModel):
  goal: str
  tasks: list[Task]

# ----------------------------------------------------------------------------
# Get our task list.
# ----------------------------------------------------------------------------
def create_plan(prompt: str) -> Plan:
    """Analyze the given prompt to build a plan.

    Build a plan based on the given prompt. The plan includes a goal and a
    list of tasks.

    Args:
        prompt: A string with the user prompt.

    Returns:
        An object that conforms to the PLAN_SCHEMA
    """
    messages: list[Message] = []

    # Define our initial messages for this task.
    messages.extend(
        [
            Message(role="system", content=PLAN_PROMPT),
            Message(
                role="user",
                content=f"Please analyze the following request and define the tasks needed to complete it: {prompt}",
            ),
        ]
    )

    response = chat(
        model=PLAN_MODEL,
        messages=messages,
        options=PLAN_OPTIONS,
        format=Plan.model_json_schema(),
    )

    plan = Plan.model_validate_json(str(response.message.content))

    return plan
