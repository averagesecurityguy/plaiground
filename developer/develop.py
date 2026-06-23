import os
import datetime

from pathlib import Path
from typing import Callable

from tools import get_tool_calls, file_tools

from ollama import chat, Message

# -----------------------------------------------------------------------------
# Define global variables
# -----------------------------------------------------------------------------
DEV_MODEL = "qwen2.5-coder:3b"
DEV_PROMPT = Path("./prompts/develop.md").read_text()
DEV_OPTIONS = {
    "temperature": 0.7,
    "top_p": 0.8,
    "top_k": float(20),
    "min_p": 0.0,
    "num_ctx": float(32768),
}
DEV_BEARINGS = f"""
    Your current working directory is: {os.getcwd()}
    Your operating system is: {os.uname()}
    The current date is: {datetime.date.today()}
"""


# -----------------------------------------------------------------------------
# Execute a system administration task
# -----------------------------------------------------------------------------
def build(prompt: str) -> str:
    """Build what is required by the prompt.

    Args:
        prompt: A string with the build prompt.
        tools: An object defining the available tools.

    Returns:
        A string with the results of the build process.
    """
    messages: list[Message] = []
    tools: list[Callable] = [ x for x in file_tools.values() ]

    # Define our initial messages for this task.
    messages.extend(
        [
            Message(role="system", content=DEV_PROMPT),
            Message(role="user", content=DEV_BEARINGS),
            Message(role="user", content=prompt),
        ]
    )

    while True:
        response = chat(
            model=DEV_MODEL, messages=messages, tools=tools, options=DEV_OPTIONS
        )

        messages.append(response.message)
        calls = get_tool_calls(response)

        for call in calls:
            if call["name"] in file_tools:
                print("-- Command " + "-" * 68)
                print(f"Function: {call['name']}")
                print(f"Args: {call['arguments']}")

                try:
                    result = file_tools[call["name"]](**call["arguments"])

                except Exception as e:
                    result = str(e)

                print(f"Result:\n{result}")
                print("-" * 79)

                messages.append(
                    Message(role="tool", tool_name=call["name"], content=result)
                )
            else:
                break

    return str(response.message.content)
