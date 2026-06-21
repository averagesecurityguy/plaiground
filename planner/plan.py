import json

from pathlib import Path

from jsonschema import Draft202012Validator
from ollama import chat

#-----------------------------------------------------------------------------
# Define global variables
#-----------------------------------------------------------------------------
PLAN_MODEL = 'qwen2.5-coder:3b'
PLAN_PROMPT = Path('./prompts/plan.md').read_text()
PLAN_SCHEMA = json.loads(Path('./schemas/plan.json').read_text())
PLAN_OPTIONS = {
    "temperature": 0.4,
    "num_ctx": 8192
}
# VALIDATOR = Draft202012Validator(ANALYZER_SCHEMA)
# INVALID_JSON_PROMPT = "Return a new JSON object that addresses the errors above."
# INVALID_SCHEMA_PROMPT = "Return a new JSON object that addresses the schema errors above."


#-----------------------------------------------------------------------------
# Get our task list.
#-----------------------------------------------------------------------------
def create_plan(prompt: str, tools: object) -> object:
    """Analyze the given prompt to build a plan.

    Build a plan based on the given prompt. The plan includes a goal and a
    list of tasks.

    Args:
        prompt: A string with the user prompt.

    Returns:
        An object that conforms to the PLAN_SCHEMA
    """
    messages = []

    # Define our initial messages for this task.
    messages.extend(
        [
            {'role': 'user', 'content': PLAN_PROMPT},
            {'role': 'user', 'content': f'Please analyze the following request and define the tasks needed to complete it: {prompt}'},
        ]
    )

    response = chat(
        model=PLAN_MODEL,
        messages=messages,
        tools=tools,
        options=PLAN_OPTIONS,
        format=PLAN_SCHEMA
    )

    # done = False
    # data = {}
    # while not done:
    #     try:
    #         data = json.loads(response.message.content)
    #         VALIDATOR.validate(data)
    #         done = True

    #     except ValueError as e:
    #         messages = [
    #             {'role': 'user', 'content': response.message.content},
    #             {'role': 'user', 'content': str(e)},
    #             {'role': 'user', 'content': INVALID_JSON_PROMPT},
    #         ]

    #         print('Fixing JSON error.')
    #         response = chat(
    #             model=ANALYZER,
    #             messages=messages,
    #             tools=tools,
    #             options=OPTIONS,
    #             format=ANALYZER_SCHEMA
    #         )

    #     except jsonschema.exceptions.ValidationError as e:
    #         messages = [
    #             {'role': 'user', 'content': response.message.content},
    #             {'role': 'user', 'content': str(e)},
    #             {'rile': 'user', 'content': INVALID_SCHEMA_PROMPT},
    #         ]

    #         print('Fixing schema error.')
    #         response = chat(
    #             model=ANALYZER,
    #             messages=messages,
    #             tools=tools,
    #             options=OPTIONS,
    #             format=ANALYZER_SCHEMA
    #         )

    return json.loads(response.message.content)
