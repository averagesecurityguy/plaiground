import os
import datetime

from pathlib import Path

from ollama import chat

#-----------------------------------------------------------------------------
# Define global variables
#-----------------------------------------------------------------------------
CMD_MODEL = 'qwen3.5:2b'
CMD_PROMPT = Path('./prompts/admin.md').read_text()
CMD_OPTIONS = {
    "temperature": 0.4,
    "num_ctx": 32768,
}
CMD_BEARINGS = f"""
    Your current working directory is: {os.getcwd()}
    Your operating system is: {os.uname()}
    The current date is: {datetime.date.today()}
"""

#-----------------------------------------------------------------------------
# Execute a system administration task
#-----------------------------------------------------------------------------
def execute_command(prompt: str, tools: object) -> str:
    """Execute on the prompt.

    Execute one or more commands based on the content of the prompt.

    Args:
        prompt: A string with the command prompt.
        tools: An object defining the available tools.

    Returns:
        A string with the results of the command execution.
    """
    messages = []

    # Define our initial messages for this task.
    messages.extend(
        [
            {'role': 'user', 'content': CMD_BEARINGS},
            {'role': 'user', 'content': CMD_PROMPT},
            {'role': 'user', 'content': prompt}
        ]
    )

    while True:
        response = chat(
            model=CMD_MODEL,
            messages=messages,
            tools=tools,
            options=CMD_OPTIONS,
            think=False
        )

        messages.append(response.message)

        if response.message.tool_calls is not None:
            for tc in response.message.tool_calls:
                if tc.function.name in tools:
                    print('-- Command ' + '-' * 68)
                    print(f'Function: {func}')
                    print(f'Args: {args}')

                    try:
                        result = tools.all_tools[tc.function.name](**tc.function.arguments)

                    except Exception as e:
                        result = str(e)
                                    
                    print(f'Result:\n{result}')
                    print('-' * 79)

                    messages.append(
                        {'role': 'tool', 'tool_name': tc.function.name, 'content': result}
                    )
        else:
            break

    return response.message.content
