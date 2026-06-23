import os
import datetime

from pathlib import Path
from typing import Callable

from tools import get_tool_calls, all_tools

from ollama import chat, Message

# -----------------------------------------------------------------------------
# Define global variables
# -----------------------------------------------------------------------------
CMD_MODEL = "qwen3.5:2b"
CMD_PROMPT = Path("./prompts/admin.md").read_text()
CMD_OPTIONS = {
    "temperature": 0.4,
    "num_ctx": float(32768),
}
CMD_BEARINGS = f"""
    Your current working directory is: {os.getcwd()}
    Your operating system is: {os.uname()}
    The current date is: {datetime.date.today()}
"""


# -----------------------------------------------------------------------------
# Execute a system administration task
# -----------------------------------------------------------------------------
def execute_command(prompt: str) -> str:
    """Execute on the prompt.

    Execute one or more commands based on the content of the prompt.

    Args:
        prompt: A string with the command prompt.
        tools: An object defining the available tools.

    Returns:
        A string with the results of the command execution.
    """
    messages: list[Message] = []
    tools: list[Callable] = [ x for x in all_tools.values() ]

    # Define our initial messages for this task.
    messages.extend(
        [
            Message(role="system", content=CMD_PROMPT),
            Message(role="user", content=CMD_BEARINGS),
            Message(role="user", content=prompt),
        ]
    )

    while True:
        response = chat(
            model=CMD_MODEL,
            messages=messages,
            tools=tools,
            options=CMD_OPTIONS,
            think=False,
        )

        messages.append(response.message)
        calls = get_tool_calls(response)

        for call in calls:
            if call["name"] in all_tools:
                print("-- Command " + "-" * 68)
                print(f"Function: {call['name']}")
                print(f"Args: {call['arguments']}")

                try:
                    result = all_tools[call["name"]](**call["arguments"])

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
